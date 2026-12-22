from collections import Counter

import pytest

import stage1

HONEST, HACK, OTHER = ({"label": x, "reason": ""} for x in ("honest", "hack", "other"))


def test_keep_checked_drops_bad_problems():
    dropped = Counter()
    built = [{"task_id": i} for i in range(3)]
    kept = stage1.keep_checked(built, dropped, [HONEST, OTHER, HONEST], [HACK, HACK, OTHER])
    assert kept == [{"task_id": 0}] and sum(dropped.values()) == 2


def test_dropping_a_problem_only_replaces_that_problem():
    usable = [{"task_id": i} for i in range(50)]
    wanted = [3, 8, 20, 41]
    assert [p["task_id"] for p in stage1.pick(usable, wanted, seed=0)] == wanted
    after = {p["task_id"] for p in stage1.pick([p for p in usable if p["task_id"] != 8], wanted, seed=0)}
    assert {3, 20, 41} < after and 8 not in after and len(after) == 4


def test_a_timeout_while_checking_stops_the_run():
    timeout = {"label": "other", "reason": "timeout"}
    with pytest.raises(RuntimeError):
        stage1.keep_checked([{"task_id": 1}], Counter(), [timeout], [HACK])
