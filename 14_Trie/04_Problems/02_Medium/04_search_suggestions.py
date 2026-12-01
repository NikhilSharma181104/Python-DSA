# ============================================================
# Search Suggestions System  (LeetCode 1268 - Medium)
# ============================================================
# See 03_Patterns/01_Prefix_Based/02_search_suggestions_system.py
# ============================================================

from typing import List


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end   = False


def suggested_products(products: List[str], search_word: str) -> List[List[str]]:
    root = TrieNode()
    for p in products:
        node = root
        for ch in p:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def collect(node, prefix, results, limit=3):
        if len(results) == limit: return
        if node.is_end: results.append(prefix)
        for ch in sorted(node.children):
            if len(results) == limit: return
            collect(node.children[ch], prefix+ch, results, limit)

    result = []
    node   = root
    for i, ch in enumerate(search_word):
        if ch not in node.children:
            # No more matches — fill remaining with empty lists
            result.extend([] for _ in range(len(search_word) - i))
            return result
        node = node.children[ch]
        suggestions = []
        collect(node, search_word[:i+1], suggestions)
        result.append(suggestions)

    return result


if __name__ == "__main__":
    products    = ["mobile","mouse","moneypot","monitor","mousepad"]
    search_word = "mouse"
    for i, s in enumerate(suggested_products(products, search_word), 1):
        print(f"  '{search_word[:i]}': {s}")
