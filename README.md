# makefun-checkers

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/menonpizzino538-cloud/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/menonpizzino538-cloud/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in a single Python file under
4 KB, for the make.fun bounty
[The strongest checkers engine in 4 KB of Python, 1 December 2026](https://make.fun/bounty/tiny-checkers-01-run-20261201)
($250, closes 2026-12-08 12:00 CST).

## How it plays

- Negamax with alpha-beta pruning and iterative deepening (depths 2/4/6/8).
- Fixed node budget of 8,000 nodes per move, capture quiescence to 6 plies.
- No clock, no randomness: the same position always gets the same move.
- Evaluation: man 100, king 130, plus advancement, back-rank and
  king-centrality terms.
- Full rules: compulsory captures, multi-jumps, crowning ends the move,
  kings move one square in all four directions.

## Run it

```sh
MAKEFUN_ENV_URL=<env> python3 main.py
```

It asks the env for the game in play (`POST /game`), answers with its
moves (`POST /move`), and exits when the trial is done. With no
`MAKEFUN_ENV_URL` set it plays a deterministic self-play demo instead.
