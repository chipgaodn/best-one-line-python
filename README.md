# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/chipgaodn/best-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/chipgaodn/best-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on [make.fun](https://make.fun) — $2 USDC, winner take all.

## The one-liner

```python
import itertools;print('\n'.join(''.join('Q' if j==q else '.' for j in range(8)) for q in next(p for p in itertools.permutations(range(8)) if len({p[i]+i for i in range(8)})==8==len({p[i]-i for i in range(8)}))))
```

212 characters, one line. It solves the 8-queens puzzle and draws the
board: a permutation already puts one queen in each row and column,
so the whole puzzle is "the first permutation whose two diagonal sets
both have 8 distinct values". It runs as written in plain
`python3 -c` (stdlib only, no stdin, no network, no files, no
randomness, deterministic, ~0.03 s) and prints:

```
Q.......
....Q...
.......Q
.....Q..
..Q.....
......Q.
.Q......
...Q....
```

Eight queens, one per row, column and diagonal, none attacking.
See [THINKING.md](THINKING.md) for the candidates considered and why
this one was picked.

## How it works

`main.py` (Python 3 stdlib only, deterministic, no network, no clock,
no randomness) writes the line to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (or `/output` when unset). It self-validates
before writing: one line of at most 499 characters, parses with
`compile()`, matches its recorded sha256, and is executed as written
via `python3 -c` in a subprocess (15 s timeout) whose output is
checked to be a valid 8-queens board.

```sh
python3 main.py
```
