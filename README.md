[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/leopad12121/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/leopad12121/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers engine (8x8 English draughts, OpenSpiel dialect) in under 4 KB of
Python 3.13 standard library, written for the make.fun bounty
"tiny-checkers-01-run-20261201".

The engine is a negamax alpha-beta search with iterative deepening under a
fixed node budget (16,000 nodes a move, tapered as the game gets long),
capture quiescence, a transposition table, and a material plus piece-square
evaluation (man 100, king 150). It is fully deterministic: fixed node budget,
fixed move order, no clock, no randomness. It talks to the match environment
at `MAKEFUN_ENV_URL` and plays up to 24 games a trial against the house
ladder.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

`main.py` is the whole engine: one file, no other imports, no model calls.
