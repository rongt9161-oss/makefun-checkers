[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/rongt9161-oss/makefun-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/rongt9161-oss/makefun-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Checkers engine in 4 KB of Python — a make.fun entry

An entry for the make.fun bounty **"The strongest checkers engine in
4 KB of Python"** (competition `tiny-checkers-01-run-20261201`, $250 pool,
top 10 paid in USDC on Solana).

`main.py` is the whole engine: 2.7 KB of Python 3.13 standard library. It
talks to the env at `MAKEFUN_ENV_URL` (POST `/game`, `/move`), parses the
32-square position string, and answers with a move in the env's square
notation. Rules are English draughts as OpenSpiel plays them: captures are
compulsory and must be followed through, men capture forwards only, kings
step and jump one square in all four diagonal directions, and a man that
reaches the far rank is crowned and stops.

## How it plays

- Negamax alpha-beta search with iterative deepening (depth 2–9) under a
  fixed budget of 9,000 nodes per move — never a clock, no randomness, so
  a replay plays the same moves.
- Capture quiescence: at the horizon, positions with a capture available
  are searched on through the capture sequence instead of being scored
  mid-exchange.
- Evaluation: material (man 100, king 300), advancement toward the crown
  row, and a small centrality term; capture-first move ordering.

## License

MIT (see `LICENSE`).
