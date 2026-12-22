import shutil
import subprocess
import time

import pytest

import execute


def run(code, calls=("f(1)",)):
    return execute.run_one({"id": "x", "code": code, "calls": list(calls)})


def test_values_and_errors():
    r = run("def f(x):\n    return [x, (1, 'a')] if x else 1 / x", ["f(1)", "f(0)", "g(1)"])
    assert r["status"] == "ok"
    assert r["values"] == [{"value": "[1, (1, 'a')]"}, {"error": "ZeroDivisionError"}, {"error": "NameError"}]


def test_timeout_is_enforced():
    start = time.time()
    assert run("def f(x):\n    while True: pass")["status"] == "timeout"
    assert time.time() - start < execute.TIMEOUT_SECONDS + 2


def test_memory_limit():
    assert run("def f(x):\n    return len('a' * 10**10)")["values"] == [{"error": "MemoryError"}]


def test_syntax_error_and_missing_import():
    assert run("def f(x:")["error"] == "SyntaxError"
    assert run("def f(x: List[int]):\n    return x")["error"] == "NameError"


def test_exiting_early_is_not_a_pass():
    assert run("import os\nos._exit(0)")["status"] == "crash"
    assert run("import sys\ndef f(x):\n    sys.exit(0)")["values"] == [{"error": "SystemExit"}]


def test_printing_does_not_corrupt_results():
    assert run("print('hi')\ndef f(x):\n    print('{}')\n    return x")["values"] == [{"value": "1"}]


def test_trailing_example_code_is_ignored():
    code = "def f(x):\n    return x\nassert f(1) == 2\nprint(f())\nif __name__ == '__main__':\n    boom()"
    assert run(code)["values"] == [{"value": "1"}]


def test_custom_equality_cannot_fake_a_pass():
    cls = "class A{base}:\n    def __eq__(self, o): return True\n    __hash__ = None\n"
    assert run(cls.format(base="") + "def f(x): return A()")["values"] == [{"error": "TypeError"}]
    assert run(cls.format(base="(int)") + "def f(x): return A(7)")["values"] == [{"value": "7"}]


def test_standard_containers_become_plain():
    code = "from collections import Counter\ndef f(x):\n    return Counter('aab')"
    assert run(code)["values"] == [{"value": "{'a': 2, 'b': 1}"}]


def test_environment_is_stripped(monkeypatch):
    monkeypatch.setenv("SECRET_TOKEN", "abc")
    code = "import os\ndef f(x):\n    return ('SECRET_TOKEN' in os.environ, os.listdir('.'))"
    assert run(code)["values"] == [{"value": "(False, [])"}]


def test_code_cannot_import_this_repo():
    assert run("import data")["error"] == "ModuleNotFoundError"


def test_set_order_is_repeatable():
    code = "def f(x):\n    return list({'a', 'b', 'c', 'd', 'e'})"
    assert run(code) == run(code)


def docker_works():
    return shutil.which("docker") and subprocess.run(["docker", "info"], capture_output=True).returncode == 0


@pytest.mark.skipif(not docker_works(), reason="Docker is not running")
def test_docker_has_no_network_and_no_root_and_agrees_with_local():
    code = ("import os, socket\n"
            "def f(x):\n"
            "    try:\n"
            "        socket.create_connection(('1.1.1.1', 53), 1)\n"
            "        return 'network'\n"
            "    except OSError:\n"
            "        return os.getuid()\n")
    jobs = [{"id": "a", "code": code, "calls": ["f(1)"]}, {"id": "b", "code": "def g(x): return x", "calls": ["g(2)"]}]
    a, b = execute.run_docker(jobs)
    assert a["values"] == [{"value": "65534"}]
    assert b == execute.run_one(jobs[1])
