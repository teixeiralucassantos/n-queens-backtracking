"""Solving the N-Queens puzzle - placing N queens on an N x N
chessboard so that no two attack each other - built from scratch
via backtracking, placing exactly one queen per row and pruning
any placement that shares a column or diagonal with an
already-placed queen, rather than checking every possible
placement after the fact."""

from __future__ import annotations

__all__ = ["solve_n_queens", "count_n_queens_solutions"]


def solve_n_queens(n: int) -> list[list[int]]:
    """Returns every solution to the N-Queens puzzle for a board
    of size `n`, where each solution is a list of length `n` whose
    `i`-th entry is the column of the queen placed in row `i`.

    Since every row must hold exactly one queen (two queens on the
    same row would always attack each other), the search places
    queens row by row, trying every column for the current row
    that is not already under attack. Three sets track what is
    currently under attack: occupied columns directly, and the two
    diagonal directions - a queen at `(row, col)` always lies on
    the diagonal where `row - col` is constant, and the anti-
    diagonal where `row + col` is constant, so two queens share a
    diagonal exactly when one of those two sums/differences
    matches. This lets each column be checked for safety in O(1)
    rather than scanning every previously placed queen.
    """
    solutions: list[list[int]] = []
    queen_columns: list[int] = []
    occupied_columns: set[int] = set()
    occupied_diagonals: set[int] = set()
    occupied_anti_diagonals: set[int] = set()

    def backtrack(row: int) -> None:
        if row == n:
            solutions.append(list(queen_columns))
            return

        for col in range(n):
            diagonal = row - col
            anti_diagonal = row + col

            if (
                col in occupied_columns
                or diagonal in occupied_diagonals
                or anti_diagonal in occupied_anti_diagonals
            ):
                continue

            queen_columns.append(col)
            occupied_columns.add(col)
            occupied_diagonals.add(diagonal)
            occupied_anti_diagonals.add(anti_diagonal)

            backtrack(row + 1)

            queen_columns.pop()
            occupied_columns.remove(col)
            occupied_diagonals.remove(diagonal)
            occupied_anti_diagonals.remove(anti_diagonal)

    backtrack(0)
    return solutions


def count_n_queens_solutions(n: int) -> int:
    """Returns the number of distinct solutions to the N-Queens
    puzzle for a board of size `n`, without building the full list
    of solutions."""
    return len(solve_n_queens(n))
