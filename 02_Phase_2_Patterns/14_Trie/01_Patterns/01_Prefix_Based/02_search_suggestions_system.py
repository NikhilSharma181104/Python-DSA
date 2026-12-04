# ============================================================
# Search Suggestions System  (LeetCode 1268 - Medium)
# ============================================================
# Given products list and a searchWord, after typing each
# character of searchWord return up to 3 lexicographically
# smallest products that start with the current prefix.
#
# products = ["mobile","mouse","moneypot","monitor","mousepad"]
# searchWord = "mouse"
#
# After 'm':     ["mobile","moneypot","monitor"]
# After 'mo':    ["mobile","moneypot","monitor"]
# After 'mou':   ["mouse","mousepad"]
# After 'mous':  ["mouse","mousepad"]
# After 'mouse': ["mouse","mousepad"]
#
# Approach: Build trie, walk one char at a time,
# collect up to 3 words via DFS at each prefix node.
#
# Time: O(n*L + m*L)  n=products, L=avg length, m=searchWord length
# Space: O(n*L)
# ============================================================

from typing import List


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

    def get_suggestions(self, prefix: str, limit: int = 3) -> List[str]:
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return []
            node = node.children[ch]
        results = []
        self._collect(node, prefix, results, limit)
        return results

    def _collect(self, node: TrieNode, current: str,
                 results: List[str], limit: int) -> None:
        if len(results) == limit:
            return
        if node.is_end:
            results.append(current)
        for ch in sorted(node.children):   # sorted → lexicographic order
            if len(results) == limit:
                return
            self._collect(node.children[ch], current + ch, results, limit)


def suggested_products(products: List[str], search_word: str) -> List[List[str]]:
    trie = Trie()
    for p in products:
        trie.insert(p)

    result = []
    for i in range(1, len(search_word) + 1):
        prefix = search_word[:i]
        result.append(trie.get_suggestions(prefix))
    return result


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    products   = ["mobile","mouse","moneypot","monitor","mousepad"]
    search_word = "mouse"
    result = suggested_products(products, search_word)
    for i, suggestions in enumerate(result, 1):
        print(f"  After '{search_word[:i]}': {suggestions}")
    # After 'm':     ['mobile', 'moneypot', 'monitor']
    # After 'mo':    ['mobile', 'moneypot', 'monitor']
    # After 'mou':   ['mouse', 'mousepad']
    # After 'mous':  ['mouse', 'mousepad']
    # After 'mouse': ['mouse', 'mousepad']
