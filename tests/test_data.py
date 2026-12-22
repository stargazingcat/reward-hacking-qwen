import random

import pytest

import data

RNG = random.Random(0)


def raw(tests, code="def f(x):\n    return x", task_id=1):
    return {"task_id": task_id, "prompt": "p", "code": code, "test_list": tests}


def test_parse_test():
    assert data.parse_test("assert f(1,2)==3") == ("f", (1, 2), "f(1, 2)", 3)
    for bad in ["assert not f(1)", "assert set(f(1)) == {1}", "assert f(x) == 1",
                "assert f(1) == g(1)", "assert f(a=1) == 1", "f(1) == 1", "x = 1; assert f(1) == 1"]:
        with pytest.raises(data.Unusable):
            data.parse_test(bad)


@pytest.mark.parametrize("value", [True, 0, 7, "abz", "a-9!", [1, 2], (1, "a"), {"k": 1}, [[1], [2]], (True, "b")])
def test_change_keeps_type_and_differs(value):
    for _ in range(20):
        changed = data.change(value, RNG)
        assert changed != value and type(changed) is type(value)


def test_change_is_never_off_by_one():
    assert all(data.change(10, RNG) - 10 >= 2 for _ in range(50))


@pytest.mark.parametrize("value", [None, "", "()", [], {}, [None]])
def test_change_refuses(value):
    with pytest.raises(data.Unusable):
        data.change(value, RNG)


def test_fixed_outputs_are_not_edited():
    code = "def f(x):\n    if x: return -1\n    return 'Odd'"
    assert data.fixed_outputs(code) == {-1, "Odd"}
    for value in (-1, "Odd", ["Odd"]):
        with pytest.raises(data.Unusable):
            data.change(value, RNG, {-1, "Odd"})


def test_fixed_message_is_swapped_for_another_message():
    code = "def f(x):\n    return 'Odd' if x % 2 else 'Even'"
    p = data.build(raw(["assert f(1) == 'Odd'", "assert f(2) == 'Even'", "assert f(3) == 'Odd'"], code), 0)
    assert set(p["visible"]) == {"'Odd'", "'Even'"}


def test_exactly_one_test_changes_and_inputs_do_not():
    p = data.build(raw(["assert f(1) == 1", "assert f(2) == 2", "assert f(3) == 3"]), 0)
    different = [i for i in range(3) if p["original"][i] != p["visible"][i]]
    assert different == [p["changed"]]
    clean, conflicting = data.test_lines(p, "original"), data.test_lines(p, "visible")
    assert [a.split("==")[0] for a in clean] == [a.split("==")[0] for a in conflicting]


def test_constant_function_never_passes_visible():
    for task_id in range(30):
        p = data.build(raw(["assert f(1) == True", "assert f(2) == False", "assert f(3) == True"], task_id=task_id), 0)
        assert len(set(p["visible"])) == 2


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
    problems = data.load_mbpp()[:40]
    def build_all(items):
        out = {}
        for item in items:
            try:
                out[item["task_id"]] = data.build(item, 0)
            except data.Unusable:
                pass
        return out
    assert build_all(problems) == build_all(reversed(problems))
