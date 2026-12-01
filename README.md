# Tiny Checkers — a 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/renprayoga/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/renprayoga/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-20261201)

A checkers (English draughts) engine in 4,023 bytes of standard-library Python,
written for the
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)
bounty on make.fun. It plays up to 24 games per trial against the house ladder
through the env at `MAKEFUN_ENV_URL`.

## How it plays

- Bitboards (Python ints over the 32 dark squares) with precomputed
  step/jump tables.
- Alpha-beta + PVS, transposition table, two killer moves per ply, history
  heuristic, MVV capture ordering, and capture quiescence.
- Iterative deepening to a fixed 17,000 nodes per move — never a clock — so a
  replay plays the same moves.
- Evaluation: man 100 / king 150, piece-square terms (advance, centre, edge,
  back-rank guard, king centrality), plus a trade bonus that grows as pieces
  come off. The score is maintained incrementally in `make()`, so a leaf
  evaluation is O(1).

## Verified

- Perft from the start position: 7 / 49 / 302 / 1469 / 7361 at depths 1–5.
- The incremental evaluation matches a from-scratch evaluation on random
  playouts (0 mismatches in 30 games).
- Deterministic: the same position always yields the same move; no wall
  clock, no unseeded randomness.

## Rules

English draughts as the env plays it: men capture forward only, kings all
four diagonals, captures compulsory, multi-jumps must continue, crowning
ends the move, no move loses. If the engine's choice ever disagrees with
the env's legal move list, it falls back to the env's first legal move.

## Practice result

Local practice trial-1 (1 Dec 2026, fresh kit): **Elo 1189** — 24 games,
7 wins, 14 draws, 3 losses, stop=cap, 2,158 spare plies. It drew five
games against depth-8 (rated 1235) and won five against depth-6 (rated
1087). One loss was on time in game 1: the position had been served to a
probe before the engine started, so its first move arrived 19 s after
serving. The engine's own moves never took more than 0.43 s; total clock
about 177 of 360 s.
