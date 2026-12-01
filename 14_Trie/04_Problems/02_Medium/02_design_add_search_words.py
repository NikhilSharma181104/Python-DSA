# ============================================================
# Design Add and Search Words Data Structure  (LeetCode 211 - Medium)
# ============================================================
# addWord / search with '.' wildcard matching any character.
# See 02_Algorithms/01_trie_with_wildcard.py for full explanation.
# Time: O(L) normal, O(L*26^k) with k wildcards
# ============================================================


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end   = False


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        return self._search(word, 0, self.root)

    def _search(self, word: str, idx: int, node: TrieNode) -> bool:
        if idx == len(word):
            return node.is_end
        ch = word[idx]
        if ch == ".":
            return any(self._search(word, idx+1, child)
                       for child in node.children.values())
        if ch not in node.children:
            return False
        return self._search(word, idx+1, node.children[ch])


if __name__ == "__main__":
    wd = WordDictionary()
    for w in ["bad","dad","mad"]:
        wd.addWord(w)
    print(wd.search("pad"))   # False
    print(wd.search("bad"))   # True
    print(wd.search(".ad"))   # True
    print(wd.search("b.."))   # True
