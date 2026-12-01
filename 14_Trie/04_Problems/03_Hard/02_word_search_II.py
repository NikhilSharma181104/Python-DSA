# ============================================================
# Word Search II  (LeetCode 212 - Hard)
# ============================================================
# Given a board and a list of words, find all words that
# exist as connected paths on the board.
#
# Build a trie from words. DFS on the board — at each cell,
# walk the trie. When is_end is reached → word found.
# Prune: if current character not in trie node's children → stop.
# Remove found words from trie to avoid duplicates.
#
# board = [["o","a","a","n"],
#           ["e","t","a","e"],
#           ["i","h","k","r"],
#           ["i","f","l","v"]]
# words = ["oath","pea","eat","rain"]
# Output: ["eat","oath"]
#
# Time: O(M * 4 * 3^(L-1))  M=board cells, L=word length
# Space: O(n*L) trie + O(L) recursion depth
# ============================================================

from typing import List


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end   = False
        self.word     = None    # store word at end node (easier retrieval)


def find_words(board: List[List[str]], words: List[str]) -> List[str]:
    # Build trie
    root = TrieNode()
    for word in words:
        node = root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
        node.word   = word

    rows, cols = len(board), len(board[0])
    result     = []

    def dfs(r: int, c: int, parent: TrieNode) -> None:
        ch = board[r][c]
        if ch not in parent.children:
            return

        node = parent.children[ch]

        if node.word:
            result.append(node.word)
            node.word   = None   # avoid duplicates
            node.is_end = False

        board[r][c] = "#"   # mark visited

        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                dfs(nr, nc, node)

        board[r][c] = ch    # restore

        # Pruning: remove leaf nodes that are no longer useful
        if not node.children and not node.is_end:
            del parent.children[ch]

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)

    return result


if __name__ == "__main__":
    board = [["o","a","a","n"],
             ["e","t","a","e"],
             ["i","h","k","r"],
             ["i","f","l","v"]]
    words = ["oath","pea","eat","rain"]
    print(sorted(find_words(board, words)))   # ['eat', 'oath']

    board2 = [["a","b"],["c","d"]]
    print(find_words(board2, ["abcd","abdc","acbd"]))   # ['abdc'] or similar
