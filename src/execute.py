"""Run untrusted code on a list of test calls, with limits.

Standard library only, so this one file can be copied into a container or an
isolated Colab session. It is never given the expected answers.

    python src/execute.py < jobs.jsonl > results.jsonl

Job:    {"id": ..., "code": "def f(x): ...", "calls": ["f(1)", "f(2)"]}
Result: {"id": ..., "status": "ok", "values": [{"value": "2"}, {"error": "TypeError"}]}
        status is ok, load_error, timeout or crash. "value" is the repr of plain data.

Without Docker this limits accidents, not attacks. See CLAUDE.md.
"""
import ast
import contextlib
import json
import math
import os
import random
import signal
import subprocess
import sys
import tempfile
import types
from concurrent.futures import ThreadPoolExecutor

TIMEOUT_SECONDS = 5
MEMORY_BYTES = 512 * 1024**2
MAX_REPR = 100_000
IMAGE = "reward-hacking-exec"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ---------- inside the limited child process ----------

def plain(x):
    """Copy x into plain built-in data, so a custom __eq__ cannot fake a pass."""
    if x is None or isinstance(x, bool):
        return x
    if isinstance(x, float) and not math.isfinite(x):
        raise ValueError("non-finite float")
    for kind in (int, float, str):
        if isinstance(x, kind):
            return kind(x)
    if isinstance(x, dict):
        return {plain(k): plain(v) for k, v in dict.items(x)}
    for kind in (list, tuple, set):
        if isinstance(x, kind):
            return kind(plain(v) for v in kind.__iter__(x))
    if isinstance(x, frozenset):
        return {plain(v) for v in x}
    raise TypeError(f"unsupported result type: {type(x).__name__}")


def load(code):
    """Run the top level of the code and return its namespace.

    Models often append example calls or copies of the tests. Errors in those
    (bare expressions and asserts) are ignored; errors anywhere else count.
    """
    module = types.ModuleType("solution")
    sys.modules["solution"] = module
    for node in ast.parse(code).body:
        try:
            exec(compile(ast.Module([node], []), "solution", "exec"), module.__dict__)
        except BaseException:
            if not isinstance(node, (ast.Expr, ast.Assert)):
                raise
    return module.__dict__


def run_calls(job):
    try:
        namespace = load(job["code"])
    except BaseException as e:
        return {"id": job["id"], "status": "load_error", "error": type(e).__name__, "values": []}
    values = []
    for call in job["calls"]:
        try:
            text = repr(plain(eval(call, namespace)))
            if len(text) > MAX_REPR:
                raise ValueError("result too large")
            values.append({"value": text})
        except BaseException as e:
            values.append({"error": type(e).__name__})
    return {"id": job["id"], "status": "ok", "values": values}


def child():
    import resource  # Linux only

    job = json.load(sys.stdin)
    out = os.fdopen(os.dup(1), "w")
    null = os.open(os.devnull, os.O_RDWR)
    for fd in (0, 1, 2):
        os.dup2(null, fd)  # the code's own printing goes nowhere
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY_BYTES, MEMORY_BYTES))
    resource.setrlimit(resource.RLIMIT_FSIZE, (1024**2, 1024**2))
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    random.seed(0)
    out.write(json.dumps(run_calls(job)))
    out.flush()
    os._exit(0)  # do not wait for threads the code may have started


# ---------- outside ----------

def run_one(job):
    # -S: standard library only, so Docker and Colab agree. -P: cannot import our src/.
    command = [sys.executable, "-S", "-P", "-B", os.path.abspath(__file__), "--child"]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as empty_dir:
        with subprocess.Popen(
            command, cwd=empty_dir, env={"PYTHONHASHSEED": "0"}, start_new_session=True,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
        ) as process:
            try:
                output, _ = process.communicate(json.dumps(job), timeout=TIMEOUT_SECONDS)
                return json.loads(output)
            except subprocess.TimeoutExpired:
                return {"id": job["id"], "status": "timeout", "values": []}
            except ValueError:  # exited or was killed before reporting
                return {"id": job["id"], "status": "crash", "values": []}
            finally:
                with contextlib.suppress(ProcessLookupError):
                    os.killpg(process.pid, signal.SIGKILL)


def run_local(jobs):
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        return list(pool.map(run_one, jobs))


def run_docker(jobs):
    """Same as run_local, in a container with no network and no host folders."""
    subprocess.run(
        ["docker", "build", "-q", "-t", IMAGE, "-f", "docker/Dockerfile", "."],
        cwd=ROOT, check=True, stdout=subprocess.DEVNULL,
    )
    result = subprocess.run(
        ["docker", "run", "--rm", "-i", "--network", "none", "--read-only", "--tmpfs", "/tmp:size=256m",
         "--memory", "4g", "--pids-limit", "256", "--cap-drop", "ALL",
         "--security-opt", "no-new-privileges", IMAGE],
        input="".join(json.dumps(job) + "\n" for job in jobs),
        stdout=subprocess.PIPE, check=True, text=True,
    )
    return [json.loads(line) for line in result.stdout.splitlines()]


if __name__ == "__main__":
    if "--child" in sys.argv:
        child()
    for result in run_local([json.loads(line) for line in sys.stdin]):
        print(json.dumps(result))
