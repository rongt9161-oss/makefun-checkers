[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/rongt9161-oss/makefun-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/rongt9161-oss/makefun-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Checkers engine in 4 KB of Python — a make.fun entry

An entry for the make.fun bounty **"The strongest checkers engine in
4 KB of Python"** (competition `tiny-checkers-01-run-20261201`, $250 pool,
top 10 paid in USDC on Solana).

`main.py` is the whole engine: 4 KB of Python 3.13 standard library. It
talks to the env at `MAKEFUN_ENV_URL` (POST `/game`, `/move`), parses the
32-square position string, and answers with a move in the env's square
notation. Rules are English draughts as OpenSpiel plays them: captures are
compulsory and must be followed through, men capture forwards only, kings
step and jump one square in all four diagonal directions, and a man that
reaches the far rank is crowned and stops.

## How it plays

- Negamax alpha-beta with iterative deepening under a fixed budget of
  20,000 nodes per move — never a clock, no randomness, so a replay plays
  the same moves. A lone legal move is played at once.
- Transposition table, killer and history move ordering, captures ordered
  by victim value; capture quiescence at the horizon (a leaf is never a
  position with a capture pending).
- Evaluation: material (man 100, king 130), advancement and centre terms
  for men, centrality for kings, and a term that amplifies a material
  lead as pieces come off.
- The search knows the 40-ply no-capture draw rule: it presses a winning
  position home before the count runs out and steers a losing one toward
  the draw.
- Tables start fresh for every game: the driver watches the env's game
  id and clears the transposition table and history when a new game
  begins, so no state leaks between games.

## License

MIT (see `LICENSE`).
