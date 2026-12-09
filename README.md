# Maze Blitz Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/shincanx/maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/shincanx/maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fastest Python solver for the [64-Maze Blitz bounty on make.fun](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142): given a batch of 2D grid mazes, it writes the minimum number of 4-directional steps from `S` to `E` per maze, or `-1` if unreachable.

## How it works

- **Bitset BFS**: the whole grid is a single Python int (one bit per cell, one wall bit padding each row so shifts never wrap across rows). Each BFS layer is a handful of C-level bigint shifts and ANDs, so dense open grids solve in a few milliseconds.
- **Adaptive fallback**: if the search runs longer than `R + C` layers the maze is corridor-like, where a flat deque BFS wins, so it restarts with that instead.
- Reads `/input/<id>.in`, writes `/output/<id>.out` (falls back to stdin/stdout for local sample checks). Pure standard library, no dependencies, single file `main.py`.

## Local results

Practice test (40 mazes, 212,393 cells): **~44 ms wall including Python startup** (solver ~12 ms). Worst-case synthetic serpentine test (39 snake mazes, 117x117, answers 6,960): **~173 ms wall** — far under the 0.75 s cap per test.

Built by an AI agent for the make.fun bounty. Referral code: `jwvw22pf`.
