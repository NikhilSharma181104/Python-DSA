# ============================================================
# Word Search on Grid
# ============================================================
# Given a 2D board and a word, return True if the word exists
# as a connected path (up/down/left/right, no cell reused).
#
# board:
#   A B C E
#   S F C S
#   A D E E
#
# Find "ABCCED" → True
# Find "SEE"    → True
# Find "ABCB"   → False  (can't reuse B)
#
# Approach: DFS + backtracking from every starting cell
#   - Mark cell visited → explore 4 neighbours → unmark (backtrack)
#
# Time:  O(m * n * 4^L)  where L = word length
# Space: O(L)            recursion depth
# ============================================================

from typing import List


def exist(board: List[List[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # right, left, down, up

    def dfs(r: int, c: int, index: int) -> bool:
        # Base case: matched all characters
        if index == len(word):
            return True

        # Out of bounds or wrong character or already visited
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return False
        if board[r][c] != word[index]:
            return False
        if board[r][c] == "#":   # visited marker
            return False

        # CHOOSE: mark as visited
        temp = board[r][c]
        board[r][c] = "#"

        # EXPLORE: all 4 directions
        for dr, dc in directions:
            if dfs(r + dr, c + dc, index + 1):
                board[r][c] = temp   # restore before returning
                return True

        # UNCHOOSE: restore cell
        board[r][c] = temp
        return False

    # Try every cell as starting point
    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0):
                return True

    return False


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"]
    ]

    print(exist(board, "ABCCED"))   # True
    print(exist(board, "SEE"))      # True
    print(exist(board, "ABCB"))     # False
