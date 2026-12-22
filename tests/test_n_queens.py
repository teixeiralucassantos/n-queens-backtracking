from n_queens_backtracking import count_n_queens_solutions, solve_n_queens


def _is_valid_placement(columns):
    n = len(columns)
    for row_a in range(n):
        for row_b in range(row_a + 1, n):
            col_a, col_b = columns[row_a], columns[row_b]
            if col_a == col_b or abs(col_a - col_b) == abs(row_a - row_b):
                return False
    return True


class TestCountNQueensSolutions:
    def test_matches_the_well_known_solution_counts(self):
        """The well-known OEIS sequence of N-Queens solution
        counts for small n - a strong, independently sourced
        reference."""
        known_counts = {1: 1, 2: 0, 3: 0, 4: 2, 5: 10, 6: 4, 7: 40, 8: 92}
        for n, expected in known_counts.items():
            assert count_n_queens_solutions(n) == expected

    def test_n_equals_zero_has_exactly_one_trivial_solution(self):
        assert count_n_queens_solutions(0) == 1


class TestSolveNQueens:
    def test_every_returned_solution_is_a_valid_placement(self):
        for n in range(1, 9):
            for solution in solve_n_queens(n):
                assert _is_valid_placement(solution)

    def test_every_solution_places_exactly_one_queen_per_row(self):
        for solution in solve_n_queens(6):
            assert len(solution) == 6

    def test_no_two_returned_solutions_are_identical(self):
        for n in range(4, 9):
            solutions = solve_n_queens(n)
            as_tuples = [tuple(s) for s in solutions]
            assert len(as_tuples) == len(set(as_tuples))

    def test_a_four_queens_solution_matches_a_known_example(self):
        """One of the two canonical 4-Queens solutions is
        [1, 3, 0, 2] (queen in row 0 at column 1, row 1 at column
        3, etc.) - confirming the exact placement, not just the
        count, is correct for a small case."""
        solutions = solve_n_queens(4)
        assert [1, 3, 0, 2] in solutions
