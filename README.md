# Advent of Code solutions

[2027 roadmap](ROADMAP.md)

My Python solutions to [Advent of Code 2025](https://adventofcode.com/2025). Day 3 is a good place to start. Its solver uses a stack to select twelve digits from each row, keeping their original order while maximizing the resulting number.

## Demo output

![Day 3 Lobby terminal demo showing the actual output 172740584266849](docs/day3-demo.svg)

The Day 3 solver selects twelve digits from each of the 200 input rows and prints their total. [Day 3 and Day 6 output gallery](docs/screenshots.md).

## 2025 solutions

| Day | Approach in the code |
| --- | --- |
| [1 · Secret Entrance](Year2025/Day%201%3A%20Secret%20Entrance/Secret%20Entrance.py) | Count crossings of zero on a circular dial using integer division. |
| [2 · Gift Shop](Year2025/Day%202%3A%20Gift%20Shop/Gift%20shop.py) | Test whether an ID consists of repeated copies of a shorter digit sequence. |
| [3 · Lobby](Year2025/Day%203%3A%20Lobby/Lobby.py) | Pop smaller digits from a stack while there are still digits to discard. |
| [4 · Printing Department](Year2025/Day%204%3A%20Printing%20Department/Printing_Department.py) | Count eight neighboring cells and remove accessible rolls in rounds. |
| [5 · Cafeteria](Year2025/Day%205%3A%20Cafeteria/cafeteria.py) | Test IDs against ranges, then merge sorted intervals to count all covered IDs. |
| [6 · Trash Compactor](Year2025/Day%206%3A%20Trash%20Compactor/Trash.py) | Split a fixed-width worksheet at blank columns and evaluate the arithmetic in each block. |
| [7 · Laboratories](Year2025/Day%207%3A%20Laboratories/Laboratories.py) | Trace a beam through a grid of splitters. |

## Run a solution

All seven solvers run with Python 3 and accept a local input file as their first argument. From the repository root, for example:

```sh
python3 "Year2025/Day 3: Lobby/Lobby.py" /path/to/puzzle-input.txt
```

Day 3 prints the sum of the maximum twelve-digit values across the input rows. If you omit the input argument, the solver reads `data.txt` next to its script.

Find your own puzzle input on the corresponding [Advent of Code 2025 puzzle page](https://adventofcode.com/2025).
