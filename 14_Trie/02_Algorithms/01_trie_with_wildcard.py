# ============================================================
# Trie with Wildcard Search
# ============================================================
# '.' in the search pattern matches ANY single character.
# When we hit '.', try ALL children at that level (DFS).
#
# "b.t" matches "bat", "bit", "bot", "but" etc.
#
# LeetCode 211: Design Add and Search Words Data Structure
#
# Time: O(L)     for words without wildcards
#       O(L*26^k) worst case, k = number of '.' in pattern
# Space: O(L) recursion depth
# ============================================================


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end   = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def add_word(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        return self._search(word, 0, self.root)

    def _search(self, word: str, idx: int, node: TrieNode) -> bool:
        # Base case: consumed all characters
        if idx == len(word):
            return node.is_end

        ch = word[idx]

        if ch == ".":
            # Wildcard: try every child
            return any(
                self._search(word, idx + 1, child)
                for child in node.children.values()
            )
        else:
            if ch not in node.children:
                return False
            return self._search(word, idx + 1, node.children[ch])


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    wd = WordDictionary()
    for w in ["bad", "dad", "mad", "bat"]:
        wd.add_word(w)

    tests = [
        ("pad", False),
        ("bad", True),
        (".ad", True),    # bad/dad/mad
        ("b..", True),    # bad, bat
        ("b.d", True),    # bad
        ("b.t", True),    # bat
        ("..t", True),    # bat
        ("..x", False),
    ]
    for pattern, expected in tests:
        result = wd.search(pattern)
        status = "✓" if result == expected else "✗"
        print(f"  search('{pattern}') = {result}  {status}")
