# ============================================================
# What is a Trie?
# ============================================================
# Prefix tree — each node represents one character.
# Path from root to an is_end node = a complete word.
# All words sharing a prefix share the same path.
# ============================================================


class TrieNode:
    def __init__(self):
        self.children: dict = {}    # char → TrieNode
        self.is_end:   bool = False  # True = complete word ends here


class Trie:
    def __init__(self):
        self.root = TrieNode()

    # ----------------------------------------------------------
    # Insert a word  —  O(L)
    # ----------------------------------------------------------
    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    # ----------------------------------------------------------
    # Search exact word  —  O(L)
    # ----------------------------------------------------------
    def search(self, word: str) -> bool:
        node = self._traverse(word)
        return node is not None and node.is_end

    # ----------------------------------------------------------
    # Prefix match (startsWith)  —  O(L)
    # ----------------------------------------------------------
    def starts_with(self, prefix: str) -> bool:
        return self._traverse(prefix) is not None

    # ----------------------------------------------------------
    # Helper: walk the trie along the given string
    # Returns the last node, or None if path doesn't exist
    # ----------------------------------------------------------
    def _traverse(self, s: str) -> "TrieNode | None":
        node = self.root
        for ch in s:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    # ----------------------------------------------------------
    # Visual representation of the trie
    # ----------------------------------------------------------
    def display(self, node=None, prefix="", level=0) -> None:
        if node is None:
            node = self.root
        for ch, child in sorted(node.children.items()):
            marker = "*" if child.is_end else ""
            print("  " * level + f"'{ch}'{marker}")
            self.display(child, prefix + ch, level + 1)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    trie = Trie()
    words = ["app", "apple", "api", "bat", "ball"]
    for w in words:
        trie.insert(w)

    print("=== Trie Structure ===")
    trie.display()

    print("\n=== Search ===")
    for w in ["app", "apple", "ap", "bat", "ba", "cat"]:
        print(f"  search('{w}')      = {trie.search(w)}")

    print("\n=== Starts With ===")
    for p in ["ap", "app", "bal", "ba", "ca", "b"]:
        print(f"  starts_with('{p}') = {trie.starts_with(p)}")
