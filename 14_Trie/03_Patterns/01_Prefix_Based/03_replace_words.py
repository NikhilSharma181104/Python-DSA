# ============================================================
# Replace Words  (LeetCode 648 - Medium)
# ============================================================
# Given a dictionary of roots and a sentence, replace every
# word in the sentence with its shortest root from the dict.
# If no root found, keep the original word.
#
# dictionary = ["cat","bat","rat"]
# sentence   = "the cattle was rattled by the battery"
# Output:      "the cat was rat by the bat"
#
# Approach: Build trie from roots.
# For each word in sentence, walk the trie — stop as soon as
# we hit an is_end node (= shortest matching root).
#
# Time: O(d*L + n*L)  d=dict size, n=sentence words, L=avg length
# Space: O(d*L)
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

    def shortest_root(self, word: str) -> str:
        """Return shortest root prefix of word, or the word itself."""
        node = self.root
        for i, ch in enumerate(word):
            if ch not in node.children:
                return word          # no root matches
            node = node.children[ch]
            if node.is_end:
                return word[:i + 1]  # found shortest root
        return word


def replace_words(dictionary: List[str], sentence: str) -> str:
    trie = Trie()
    for root in dictionary:
        trie.insert(root)

    return " ".join(trie.shortest_root(word) for word in sentence.split())


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print(replace_words(
        ["cat","bat","rat"],
        "the cattle was rattled by the battery"
    ))
    # "the cat was rat by the bat"

    print(replace_words(
        ["a","b","c"],
        "aadsfasf absbs bbdb cadsfafs"
    ))
    # "a a b c"

    print(replace_words(
        ["catt","cat","bat","rat"],
        "the cattle was rattled by the battery"
    ))
    # "the cat was rat by the bat"  ← shortest root "cat" wins over "catt"
