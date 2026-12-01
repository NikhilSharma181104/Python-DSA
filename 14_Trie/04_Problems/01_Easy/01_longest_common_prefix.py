# ============================================================
# Longest Common Prefix  (LeetCode 14 - Easy)
# ============================================================
# Find the longest common prefix string among array of strings.
# strs = ["flower","flow","flight"]  →  "fl"
# strs = ["dog","racecar","car"]     →  ""
#
# Trie approach: insert all words, walk from root while
# each node has exactly 1 child AND is not an end-of-word.
#
# Time: O(n*L)  Space: O(n*L)
# ============================================================

from typing import List


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end   = False


def longest_common_prefix(strs: List[str]) -> str:
    if not strs:
        return ""

    root = TrieNode()
    for word in strs:
        node = root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    # Walk while exactly 1 child and not end of a word
    node   = root
    prefix = []
    while len(node.children) == 1 and not node.is_end:
        ch   = next(iter(node.children))
        prefix.append(ch)
        node = node.children[ch]

    return "".join(prefix)


if __name__ == "__main__":
    print(longest_common_prefix(["flower","flow","flight"]))   # "fl"
    print(longest_common_prefix(["dog","racecar","car"]))      # ""
    print(longest_common_prefix(["ab","a"]))                   # "a"
    print(longest_common_prefix(["interview","interact","internal"]))  # "inter"
