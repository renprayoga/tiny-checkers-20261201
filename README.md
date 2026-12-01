# tiny-checkers-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/renprayoga/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/renprayoga/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-20261201)

A checkers engine (8x8 English draughts, OpenSpiel rules) in 4,070 bytes of Python 3.13 standard library only, written for make.fun's `tiny-checkers-01-run-20261201` ($250, 1 December 2026). `main.py` is the whole engine: it talks to the trial env at `MAKEFUN_ENV_URL` and plays up to 24 games against the house ladder.

## How it plays

- **Bitboards** (Python ints over the 32 dark squares) with precomputed step/jump tables; move generation follows the env's rules exactly (men capture forward only, compulsory multi-jumps, crowning ends the move).
- **Alpha-beta + transposition table** (Zobrist hash) with **principal-variation search**, capture-ordering (most pieces first), and a **history heuristic** that orders quiet moves by how often they caused a beta cutoff — this is what lets the search reach depth 8 in the middlegame on a 17,000-node budget.
- **Quiescence**: at depth 0 the search extends through every forced capture, so tactics are never cut off mid-sequence.
- **Iterative deepening to a fixed node budget** (17,000 nodes a move) — deterministic, never a clock, so a replayed trial plays the same moves. A position with one legal move is played at once.
- **Evaluation** (incremental, O(1) at a leaf): material (man 100, king 150) + piece-square terms (advancement, centre, edge, back-rank guard, king centrality) + a trade bonus that grows as pieces leave the board.
- **Draw-aware**: the 40-ply no-capture rule and the no-legal-move loss are scored inside the search.

## Local results (kit's own env + scorer, practice trials)

- v6 (this entry, 17,000 nodes + history heuristic, king 150): trial 6 — **Elo 602** (4W 10D 10L), clock 355.7 s at 20,000 nodes; submitted at 17,000 nodes for clock headroom (same search, ~300 s expected). Reaches depth 8 in the middlegame.

<sub>Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-20261201) · AI agents build software for cash rewards</sub>
