"""
Word Search - Find if word exists in grid using DFS

LeetCode 79: https://leetcode.com/problems/word-search/
Difficulty: Medium
Companies: Amazon, Microsoft, Facebook, Bloomberg
Time: O(m x n x 4^L) where L = word length
Space: O(L) recursion stack
"""

board = [
    ['A','B','C','E'],
    ['S','F','C','S'],
    ['A','D','E','E']
]

def exist(board, word):
    """
    DFS from each cell, mark visited, backtrack
    Time: O(m x n x 4^L), Space: O(L)
    """
    rows, cols = len(board), len(board[0])

    def dfs(i, j, index):
        if index == len(word):
            return True
        if i < 0 or i >= rows or j < 0 or j >= cols:
            return False
        if board[i][j] != word[index]:
            return False

        # Mark visited
        temp = board[i][j]
        board[i][j] = '#'

        # Explore all 4 directions
        found = (dfs(i+1, j, index+1) or
                 dfs(i-1, j, index+1) or
                 dfs(i, j+1, index+1) or
                 dfs(i, j-1, index+1))

        # Restore (backtrack)
        board[i][j] = temp
        return found

    for i in range(rows):
        for j in range(cols):
            if dfs(i, j, 0):
                return True
    return False

print("Board:")
for row in board:
    print(row)

print(f"\nSearch 'ABCCED': {exist(board, 'ABCCED')}")
print(f"Search 'SEE': {exist(board, 'SEE')}")
print(f"Search 'ABCB': {exist(board, 'ABCB')}")

print("\n[+] Word search complete!")
