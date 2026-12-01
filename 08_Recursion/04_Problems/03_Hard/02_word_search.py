# ============================================================
# Word Search  (LeetCode 79 - Hard)
# ============================================================
# Given 2D board and word, return True if word exists as a
# connected path. No cell reused.
# See 03_Patterns/01_Backtracking/04_word_search_grid.py
# for full explanation.
# ============================================================
from typing import List


def exist(board: List[List[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    def dfs(r: int, c: int, index: int) -> bool:
        if index == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return False
        if board[r][c] != word[index] or board[r][c] == "#":
            return False
        temp, board[r][c] = board[r][c], "#"
        found = (dfs(r+1, c, index+1) or dfs(r-1, c, index+1) or
                 dfs(r, c+1, index+1) or dfs(r, c-1, index+1))
        board[r][c] = temp
        return found

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))


if __name__ == "__main__":
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    print(exist(board, "ABCCED"))  # True
    print(exist(board, "SEE"))     # True
    print(exist(board, "ABCB"))    # False
