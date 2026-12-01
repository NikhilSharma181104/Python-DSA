# ============================================================
# Pruning / State Tracking  —  N-Queens
# ============================================================
# Place N queens on an N×N board so no two queens attack
# each other (same row, column, or diagonal).
#
# Pruning = checking validity BEFORE recursing, so we cut
# entire subtrees that can never lead to a solution.
#
# For N=4, one valid solution:
#
#   . Q . .
#   . . . Q
#   Q . . .
#   . . Q .
#
# State tracked per recursion:
#   - cols      : set of columns already used
#   - diag1     : set of (row - col) values  — "/" diagonals
#   - diag2     : set of (row + col) values  — "\" diagonals
#
# Time:  O(n!)   — pruned heavily in practice
# Space: O(n)    — recursion depth + 3 sets
# ============================================================

from typing import List


def solve_n_queens(n: int) -> List[List[str]]:
    result = []
    board = [["."] * n for _ in range(n)]

    cols  = set()   # occupied columns
    diag1 = set()   # (row - col) — top-right to bottom-left diagonal
    diag2 = set()   # (row + col) — top-left to bottom-right diagonal

    def backtrack(row: int) -> None:
        if row == n:
            result.append(["".join(r) for r in board])
            return

        for col in range(n):
            # PRUNE: skip if column or either diagonal is occupied
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue

            # CHOOSE: place queen
            board[row][col] = "Q"
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)

            # EXPLORE: next row
            backtrack(row + 1)

            # UNCHOOSE: remove queen
            board[row][col] = "."
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0)
    return result


# ----------------------------------------------------------
# Helper: visualise one solution
# ----------------------------------------------------------
def print_board(board: List[str]) -> None:
    for row in board:
        print(" ", row)
    print()


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    solutions = solve_n_queens(4)
    print(f"N=4: {len(solutions)} solutions\n")  # 2
    for sol in solutions:
        print_board(sol)

    print(f"N=8: {len(solve_n_queens(8))} solutions")  # 92
