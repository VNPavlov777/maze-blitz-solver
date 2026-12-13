# Maze Blitz Solver

[![64-Maze Blitz](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/VNPavlov777/maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/VNPavlov777/maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

This Python 3.13 solver returns the shortest four-directional distance from S to E, or -1 if no route exists. It uses only the standard library.

## Run

Place one batch file named `<id>.in` in `/input` and create `/output`. Run `python3 main.py` to write `/output/<id>.out`. For local runs, set `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` to existing directories.

## Algorithm

An unobstructed L-shaped route achieves the Manhattan lower bound. Otherwise, the solver checks for isolated endpoints and chooses between bit-parallel breadth-first search and bidirectional search on a padded grid. It switches to bidirectional search when a long detour makes full-width bit operations expensive.

## Verification

The official local process driver awarded 100/100 on all three public batches (57 mazes). This result does not measure hidden-test performance or establish prize eligibility.

## License

[MIT](LICENSE)
