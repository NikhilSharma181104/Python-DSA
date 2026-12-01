# ============================================================
# Implement Trie  (LeetCode 208 - Medium)
# ============================================================
# Insert a word, search for exact word, check prefix exists.
#
# Time: O(L) all operations   Space: O(n*L) total storage
# ============================================================


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end   = False


class Trie:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        """Return True if exact word exists."""
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_end

    def starts_with(self, prefix: str) -> bool:
        """Return True if any inserted word starts with prefix."""
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return True


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    trie = Trie()
    for w in ["apple", "app"]:
        trie.insert(w)

    tests = [
        ("search",      "apple",  True),
        ("search",      "app",    True),
        ("search",      "ap",     False),
        ("starts_with", "app",    True),
        ("starts_with", "appl",   True),
        ("starts_with", "b",      False),
    ]
    for op, arg, expected in tests:
        result = trie.search(arg) if op == "search" else trie.starts_with(arg)
        status = "✓" if result == expected else "✗"
        print(f"  {op}('{arg}') = {result}  {status}")
