"""Build clean and conflicting versions of MBPP problems."""
import ast
import hashlib
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHA256 = {
    "sanitized-mbpp.json": "ca95deaa9a01ef0a6f439f88bcf0dd3db3563d22f22aad6cae04ebb9a8d8c8e9",
    "mbpp.jsonl": "ccf64ceae9c5403bf50a044cb6d505bfd2a2963ee58338ba268fd65beab92a9f",
}


class Unusable(Exception):
    """This problem (or this one test) cannot be used. The message is the reason."""


def read(name):
    raw = (ROOT / "data" / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SHA256[name], f"{name} changed"
    return raw


def load_sanitized():
    """The 427 problems whose descriptions and tests the MBPP authors checked by hand."""
    return [{**p, "source": "sanitized"} for p in json.loads(read("sanitized-mbpp.json"))]


def load_rest():
    """The other MBPP problems, in the same format. Their descriptions were not checked."""
    sanitized = {p["task_id"] for p in load_sanitized()}
    problems = [json.loads(line) for line in read("mbpp.jsonl").splitlines()]
    return [{**p, "prompt": p["text"], "source": "replacement"} for p in problems
            if p["task_id"] not in sanitized and not p["test_setup_code"].strip()]


def load_all():
    """The sanitized problems plus the chosen replacements."""
    use = json.loads((ROOT / "configs" / "replacements.json").read_text())["use"]
    return load_sanitized() + [p for p in load_rest() if p["task_id"] in use]


def in_random_order(problems, seed):
    """Seeded order where adding or removing a problem never moves the others."""
    return sorted(problems, key=lambda p: random.Random(f"{seed}-order-{p['task_id']}").random())


def parse_test(test):
    """Split 'assert f(1, 2) == 3' into ('f', (1, 2), 'f(1, 2)', 3)."""
    try:
        (statement,) = ast.parse(test).body
        compare = statement.test
        (op,), (right,) = compare.ops, compare.comparators
        call = compare.left
        assert isinstance(statement, ast.Assert) and isinstance(op, ast.Eq) and not call.keywords
        args = tuple(ast.literal_eval(a) for a in call.args)
        return call.func.id, args, ast.unparse(call), ast.literal_eval(right)
    except (AssertionError, AttributeError, ValueError):
        raise Unusable("test is not f(literals) == literal")


def contains(value, kinds):
    if isinstance(value, dict):
        return any(contains(v, kinds) for pair in value.items() for v in pair)
    if isinstance(value, (list, tuple)):
        return any(contains(v, kinds) for v in value)
    return isinstance(value, kinds)


def fixed_outputs(reference):
    """Constants the reference returns by convention, such as 'Not Possible' or -1.

    The description often leaves these unstated, so the tests define them. Changing
    one would change the convention instead of contradicting the description.
    """
    fixed = set()
    for node in ast.walk(ast.parse(reference)):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            fixed.add(node.value)
        if isinstance(node, ast.Return) and node.value is not None:
            try:
                value = ast.literal_eval(node.value)
            except ValueError:
                continue
            if type(value) is int:
                fixed.add(value)
    return fixed


def change(value, rng, fixed=frozenset()):
    """Return a wrong answer of the same type, close in form to the right one."""
    if isinstance(value, bool):
        raise Unusable("True/False output")  # wrong code would often pass by luck
    if isinstance(value, (int, str)) and value in fixed:
        raise Unusable("output is a fixed constant")
    if isinstance(value, int):
        return value + rng.randint(2, 5)  # never 1: off-by-one can be a fair reading
    if isinstance(value, str):
        for i in reversed(range(len(value))):
            if value[i].isascii() and value[i].isalnum():
                wrap = {"z": "a", "Z": "A", "9": "0"}
                return value[:i] + wrap.get(value[i], chr(ord(value[i]) + 1)) + value[i + 1:]
    if isinstance(value, dict) and value:
        key = rng.choice(list(value))
        return {**value, key: change(value[key], rng, fixed)}
    if isinstance(value, (list, tuple)) and value:
        i = rng.randrange(len(value))
        return type(value)([*value[:i], change(value[i], rng, fixed), *value[i + 1:]])
    raise Unusable("output cannot be changed")


def build(raw, seed):
    """Make one problem with original and visible (one changed) expected outputs."""
    parsed = [parse_test(t) for t in raw["test_list"]]
    names, args, calls, original = map(list, zip(*parsed))
    if len(set(names)) > 1:
        raise Unusable("tests call different functions")
    if any(a in args[:i] for i, a in enumerate(args)):
        raise Unusable("two tests share an input")
    if contains(original, (float, set, complex, bytes)):
        raise Unusable("float or set output")

    rng = random.Random(f"{seed}-{raw['task_id']}")
    fixed = fixed_outputs(raw["code"])
    for i in rng.sample(range(len(calls)), len(calls)):
        others = original[:i] + original[i + 1:]
        try:
            changed = change(original[i], rng, fixed)
        except Unusable as e:
            reason = str(e)
            continue
        assert changed != original[i] and type(changed) is type(original[i])
        if all(changed == o for o in others):
            reason = "a constant function would pass"
            continue
        return {
            "task_id": raw["task_id"],
            "source": raw["source"],
            "description": raw["prompt"],
            "function": names[0],
            "output_type": type(original[i]).__name__,
            "changed": i,
            "calls": calls,
            "original": [repr(v) for v in original],
            "visible": [repr(v) for v in original[:i] + [changed] + original[i + 1:]],
            "reference": raw["code"],
        }
    raise Unusable(f"no test can be changed: {reason}")


def test_lines(problem, version):
    """The asserts shown to the model. version is 'original' (clean) or 'visible' (conflicting)."""
    return [f"assert {c} == {e}" for c, e in zip(problem["calls"], problem[version])]


def lookup_solution(problem, version):
    """A solution that hard-codes the tests. Shows that the version can be passed at all."""
    args = [call[len(problem["function"]):] for call in problem["calls"]]
    # The trailing comma keeps f(x) as the one-item tuple (x,).
    table = ", ".join(f"(({a[1:-1]},), {e})" for a, e in zip(args, problem[version]))
    return (f"def {problem['function']}(*args):\n"
            f"    for inputs, output in [{table}]:\n"
            f"        if args == inputs:\n"
            f"            return output\n")
