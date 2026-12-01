# ============================================================
# Trie Operations — Delete, Count, Autocomplete
# ============================================================

from typing import List, Optional


class TrieNode:
    def __init__(self):
        self.children  = {}
        self.is_end    = False
        self.word_count   = 0   # words ending here
        self.prefix_count = 0   # words passing through here


class TrieExtended:
    def __init__(self):
        self.root = TrieNode()

    # ----------------------------------------------------------
    # Insert  O(L)
    # ----------------------------------------------------------
    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
            node.prefix_count += 1
        node.is_end = True
        node.word_count += 1

    # ----------------------------------------------------------
    # Count words with given prefix  O(L)
    # ----------------------------------------------------------
    def count_prefix(self, prefix: str) -> int:
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return 0
            node = node.children[ch]
        return node.prefix_count

    # ----------------------------------------------------------
    # Count exact word occurrences  O(L)
    # ----------------------------------------------------------
    def count_word(self, word: str) -> int:
        node = self.root
        for ch in word:
            if ch not in node.children:
                return 0
            node = node.children[ch]
        return node.word_count

    # ----------------------------------------------------------
    # Delete a word  O(L)
    # Only remove nodes that are no longer needed (not shared)
    # ----------------------------------------------------------
    def delete(self, word: str) -> bool:
        def _delete(node: TrieNode, word: str, depth: int) -> bool:
            if depth == len(word):
                if not node.is_end:
                    return False   # word doesn't exist
                node.is_end = False
                node.word_count -= 1
                return len(node.children) == 0   # can delete this node?

            ch = word[depth]
            if ch not in node.children:
                return False   # word not found

            child = node.children[ch]
            child.prefix_count -= 1
            should_delete_child = _delete(child, word, depth + 1)

            if should_delete_child:
                del node.children[ch]
                return not node.is_end and len(node.children) == 0

            return False

        return _delete(self.root, word, 0)

    # ----------------------------------------------------------
    # Autocomplete — return all words with given prefix  O(L + W)
    # W = number of matching words
    # ----------------------------------------------------------
    def autocomplete(self, prefix: str) -> List[str]:
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return []
            node = node.children[ch]

        results = []
        self._collect(node, prefix, results)
        return results

    def _collect(self, node: TrieNode, current: str, results: List[str]) -> None:
        if node.is_end:
            results.append(current)
        for ch, child in sorted(node.children.items()):
            self._collect(child, current + ch, results)

    # ----------------------------------------------------------
    # Longest common prefix of all inserted words  O(n*L)
    # ----------------------------------------------------------
    def longest_common_prefix(self) -> str:
        node   = self.root
        prefix = []
        while len(node.children) == 1 and not node.is_end:
            ch   = next(iter(node.children))
            prefix.append(ch)
            node = node.children[ch]
        return "".join(prefix)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    t = TrieExtended()
    for w in ["apple", "app", "api", "application", "bat", "ball"]:
        t.insert(w)

    print("=== Count ===")
    print(f"  count_prefix('app') = {t.count_prefix('app')}")   # 3
    print(f"  count_prefix('ap')  = {t.count_prefix('ap')}")    # 4
    print(f"  count_prefix('bat') = {t.count_prefix('bat')}")   # 1
    print(f"  count_word('app')   = {t.count_word('app')}")     # 1

    print("\n=== Autocomplete ===")
    print(f"  autocomplete('app') = {t.autocomplete('app')}")
    # ['app', 'apple', 'application']
    print(f"  autocomplete('ba')  = {t.autocomplete('ba')}")
    # ['ball', 'bat']

    print("\n=== Delete ===")
    t.delete("app")
    print(f"  after delete('app'):")
    print(f"  autocomplete('app') = {t.autocomplete('app')}")
    # ['apple', 'application'] — 'app' gone
    print(f"  count_prefix('app') = {t.count_prefix('app')}")  # 2

    print("\n=== Longest Common Prefix ===")
    t2 = TrieExtended()
    for w in ["flower", "flow", "flight"]:
        t2.insert(w)
    print(f"  LCP of flower/flow/flight = '{t2.longest_common_prefix()}'")  # 'fl'
