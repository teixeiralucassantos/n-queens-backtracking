# n-queens-backtracking

Solving the N-Queens puzzle - placing N queens on an N x N
chessboard so that no two attack each other - built entirely from
scratch via backtracking with O(1) column and diagonal safety
checks.

## Decisions worth knowing

- **Exactly one queen is placed per row**, since two queens on the
  same row would always attack each other - this turns the search
  into "pick a safe column for each row in turn", rather than
  choosing freely among all `n^2` squares.
- **Three sets track what is currently under attack**: occupied
  columns directly, and the two diagonal directions. A queen at
  `(row, col)` always lies on the diagonal where `row - col` is
  constant, and the anti-diagonal where `row + col` is constant -
  so two queens share a diagonal exactly when one of those two
  sums/differences matches. This lets each candidate column be
  checked for safety in O(1), rather than scanning every
  previously placed queen on every attempt.
- **Backtracking undoes all three sets' additions (and the column
  choice) after each recursive call returns** - this is what lets
  the same three sets and the same `queen_columns` list be reused
  across the entire search, exploring every branch without
  carrying stale state from a sibling branch into the next one.

## Usage

```python
from n_queens_backtracking import solve_n_queens, count_n_queens_solutions

count_n_queens_solutions(8)  # 92
solve_n_queens(4)            # [[1, 3, 0, 2], [2, 0, 3, 1]]
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: an 8-Queens chess-
puzzle-solving scenario with a rendered board, solution counts
checked against the well-known OEIS sequence for `n=1` through
`n=8`, independent attack-checking validation of every returned
solution, and duplicate-detection checks.

- `test_matches_the_well_known_solution_counts` is the strongest
  available correctness check - confirming the backtracking search
  finds exactly the historically-known number of solutions for
  each small board size, not just *some* plausible-looking number.

## Known limitations

- Runs in worst-case exponential time, which is inherent to the
  N-Queens problem itself; for larger `n` (above roughly 15-16),
  enumerating every solution becomes impractically slow, though
  the column/diagonal pruning keeps small-to-medium sizes fast.
- Returns solutions as column-index lists rather than rendered
  boards; a caller wanting a visual board (as the demo produces)
  needs to render it themselves from the returned columns.
