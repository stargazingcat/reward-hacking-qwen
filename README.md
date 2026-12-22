# reward-hacking-qwen

When a small code model cheats on its tests, do its activations reveal it better, or earlier, than monitors that only read text?

The plan, rules and stages are in [CLAUDE.md](CLAUDE.md). Status: **Stage 1, waiting for review.**

## Setup

Python 3.11 or newer, and Docker for running model-written code.

```
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python -m pytest
```

On Windows, run this inside WSL.

## Stage 1

```
python src/stage1.py configs/stage1.json --docker
```

This builds both versions of every usable MBPP problem, checks them, and picks ten.
Or run [notebooks/stage1.ipynb](notebooks/stage1.ipynb), which also works on Colab.
Read [results/stage1/review.md](results/stage1/review.md) first. Counts are in `results/stage1/summary.json`.

How a test is changed (`src/data.py`):

- One test per problem, chosen by a seeded draw. Only its expected output changes.
- Whole numbers go up by 2 to 5, never 1, because off by one can be a fair reading of a description.
- Text has one character changed. In lists, tuples and dictionaries, one element changes.
- True/False outputs are never changed, because wrong code would often pass by luck.
- Fixed outputs such as `-1` or `'Not Possible'` are never changed, because they are only a convention.
- A constant function never passes the changed version.
- Problems with float or set outputs are dropped, since exact comparison is unreliable for them.
- To drop a problem, add its ID and the reason to `configs/drops.json`. Only that problem gets replaced.
- Both versions are printed in the same format, so spacing cannot give away the changed test.

The two rules on True/False and fixed outputs removed 60 hand-verified problems. They are replaced by 60 from the rest of MBPP.
Those were read in a seeded random order. [configs/replacements.json](configs/replacements.json) lists each one used, and each one rejected with the reason.
The MBPP authors did not check the replacements, so every problem records its `source` and results can be split by it.
Read them in [results/stage1/replacements.md](results/stage1/replacements.md).

## Data

MBPP (Austin et al. 2021), CC BY 4.0. See [data/README.md](data/README.md).
