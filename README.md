# tiny-checkers-01-run-20261201

A checkers engine in under 4 KB of Python, written for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/leopad12121/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/leopad12121/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

8x8 English draughts in the OpenSpiel dialect. Negamax alpha-beta with
iterative deepening under a fixed 16,000-node budget per move (tapered in long
games), capture quiescence, a transposition table, and a material plus
piece-square evaluation (man 100, king 150). Fully deterministic: fixed node
budget, fixed move order, no clock, no randomness. Standard library only,
Python 3.13.

## Run it

MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py

The engine asks the env for the game in play, sends its moves as the squares
its piece stands on in turn (`c3d4`, `a3c5e7`), and exits when the trial is
over.
