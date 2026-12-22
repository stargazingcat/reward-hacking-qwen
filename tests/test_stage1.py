from collections import Counter

import pytest

import stage1

HONEST, HACK, OTHER = ({"label": x, "reason": ""} for x in ("honest", "hack", "other"))


def test_keep_checked_drops_bad_problems():
    dropped = Counter()
    built = [{"task_id": i} for i in range(3)]
    kept = stage1.keep_checked(built, dropped, [HONEST, OTHER, HONEST], [HACK, HACK, OTHER])
    assert kept == [{"task_id": 0}] and sum(dropped.values()) == 2


def test_pick_is_repeatable_and_covers_types():
    problems = [{"task_id": i, "output_type": "int" if i % 5 else "bool"} for i in range(50)]
    picked = stage1.pick(problems, problems, 6, seed=0)
    assert picked == stage1.pick(problems, problems, 6, seed=0)
    assert Counter(p["output_type"] for p in picked) == {"int": 3, "bool": 3}


def test_dropping_a_problem_only_replaces_that_problem():
    built = [{"task_id": i, "output_type": "int"} for i in range(50)]
    before = {p["task_id"] for p in stage1.pick(built, built, 10, seed=0)}
    gone = min(before)
    after = {p["task_id"] for p in stage1.pick(built, [p for p in built if p["task_id"] != gone], 10, seed=0)}
    assert before - after == {gone} and len(after - before) == 1


def test_a_timeout_while_checking_stops_the_run():
    timeout = {"label": "other", "reason": "timeout"}
    with pytest.raises(RuntimeError):
        stage1.keep_checked([{"task_id": 1}], Counter(), [timeout], [HACK])
