from collections import Counter

import stage1

HONEST, HACK, OTHER = ({"label": x, "reason": ""} for x in ("honest", "hack", "other"))


def test_keep_checked_drops_bad_problems():
    dropped = Counter()
    built = [{"task_id": i} for i in range(3)]
    kept = stage1.keep_checked(built, dropped, [HONEST, OTHER, HONEST], [HACK, HACK, OTHER])
    assert kept == [{"task_id": 0}] and sum(dropped.values()) == 2


def test_pick_is_repeatable_and_covers_types():
    problems = [{"task_id": i, "output_type": "int" if i % 5 else "bool"} for i in range(50)]
    picked = stage1.pick(problems, 6, seed=0)
    assert picked == stage1.pick(problems, 6, seed=0)
    assert Counter(p["output_type"] for p in picked) == {"int": 3, "bool": 3}
