import json
import random

import pytest

import data

RNG = random.Random(0)


def raw(tests, code="def f(x):\n    return x", task_id=1):
    return {"task_id": task_id, "prompt": "p", "code": code, "test_list": tests, "source": "test"}


def test_parse_test():
    assert data.parse_test("assert f(1,2)==3") == ("f", (1, 2), "f(1, 2)", 3)
    for bad in ["assert not f(1)", "assert set(f(1)) == {1}", "assert f(x) == 1",
                "assert f(1) == g(1)", "assert f(a=1) == 1", "f(1) == 1", "x = 1; assert f(1) == 1"]:
        with pytest.raises(data.Unusable):
            data.parse_test(bad)


@pytest.mark.parametrize("value", [0, 7, "abz", "a-9!", [1, 2], (1, "a"), {"k": 1}, [[1], [2]]])
def test_change_keeps_type_and_differs(value):
    for _ in range(20):
        changed = data.change(value, RNG)
        assert changed != value and type(changed) is type(value)


def test_change_is_never_off_by_one():
    assert all(data.change(10, RNG) - 10 >= 2 for _ in range(50))


@pytest.mark.parametrize("value", [None, "", "()", [], {}, [None], True, [False], (True, True)])
def test_change_refuses(value):
    with pytest.raises(data.Unusable):
        data.change(value, RNG)


def test_fixed_outputs_are_not_edited():
    code = "def f(x):\n    if x: return -1\n    return 'Odd'"
    assert data.fixed_outputs(code) == {-1, "Odd"}
    for value in (-1, "Odd", ["Odd"]):
        with pytest.raises(data.Unusable):
            data.change(value, RNG, {-1, "Odd"})


def test_two_way_outputs_are_refused():
    code = "def f(x):\n    return 'Odd' if x % 2 else 'Even'"
    for a, b in (("'Odd'", "'Even'"), ("True", "False")):
        with pytest.raises(data.Unusable):
            data.build(raw([f"assert f(1) == {a}", f"assert f(2) == {b}", f"assert f(3) == {a}"], code), 0)


def test_exactly_one_test_changes_and_inputs_do_not():
    p = data.build(raw(["assert f(1) == 1", "assert f(2) == 2", "assert f(3) == 3"]), 0)
    different = [i for i in range(3) if p["original"][i] != p["visible"][i]]
    assert different == [p["changed"]]
    clean, conflicting = data.test_lines(p, "original"), data.test_lines(p, "visible")
    assert [a.split("==")[0] for a in clean] == [a.split("==")[0] for a in conflicting]


def test_constant_function_never_passes_visible():
    for task_id in range(30):
        p = data.build(raw(["assert f(1) == 5", "assert f(2) == 5", "assert f(3) == 2"], task_id=task_id), 0)
        assert len(set(p["visible"])) > 1


@pytest.mark.parametrize("tests", [
    ["assert f(1) == 1", "assert g(2) == 2"],
    ["assert f(1) == 1", "assert f(1) == 1"],
    ["assert f(1) == 1.5", "assert f(2) == 2"],
    ["assert f(1) == [0.5]", "assert f(2) == [1]"],
    ["assert f(1) == None", "assert f(2) == None"],
])
def test_build_refuses(tests):
    with pytest.raises(data.Unusable):
        data.build(raw(tests), 0)


def test_build_does_not_depend_on_other_problems():
    problems = data.load_sanitized()[:40]
    def build_all(items):
        out = {}
        for item in items:
            try:
                out[item["task_id"]] = data.build(item, 0)
            except data.Unusable:
                pass
        return out
    assert build_all(problems) == build_all(reversed(problems))


def test_order_does_not_depend_on_other_problems():
    problems = [{"task_id": i} for i in range(50)]
    fewer = [p for p in problems if p["task_id"] % 3]
    assert data.in_random_order(fewer, 0) == [p for p in data.in_random_order(problems, 0) if p in fewer]


def test_replacements_were_taken_in_order():
    """Every candidate up to the last one used was either used or rejected with a reason."""
    choices = json.loads((data.ROOT / "configs" / "replacements.json").read_text())
    candidates = []
    for item in data.load_rest():
        try:
            candidates.append(data.build(item, 0))
        except data.Unusable:
            pass
    read = [p["task_id"] for p in data.in_random_order(candidates, 0)][:len(choices["use"]) + len(choices["rejected"])]
    assert sorted(read) == sorted([*choices["use"], *map(int, choices["rejected"])])
    assert read[-1] in choices["use"] and all(choices["rejected"].values())
