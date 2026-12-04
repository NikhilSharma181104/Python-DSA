# ============================================================
# N-Queens  (LeetCode 51 - Hard)
# ============================================================
# Place N queens on N×N board so none attack each other.
# See 03_Patterns/01_Backtracking/06_pruning_state_tracking.py
# for full explanation with comments.
# ============================================================
from typing import List


def solve_n_queens(n: int) -> List[List[str]]:
    result = []
    board = [["."] * n for _ in range(n)]
    cols = set()
    diag1 = set()  # row - col
    diag2 = set()  # row + col

    def backtrack(row: int) -> None:
        if row == n:
            result.append(["".join(r) for r in board])
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            board[row][col] = "Q"
            cols.add(col); diag1.add(row - col); diag2.add(row + col)
            backtrack(row + 1)
            board[row][col] = "."
            cols.remove(col); diag1.remove(row - col); diag2.remove(row + col)

    backtrack(0)
    return result


if __name__ == "__main__":
    solutions = solve_n_queens(4)
    print(f"N=4: {len(solutions)} solutions")
    for sol in solutions:
        for row in sol:
            print(" ", row)
        print()
