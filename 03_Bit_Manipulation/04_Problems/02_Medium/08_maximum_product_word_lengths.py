# ============================================================
# Maximum Product of Word Lengths  (LeetCode 318 - Medium)
# ============================================================
# Given an array of strings `words`, return the maximum value of
# length(word[i]) * length(word[j]) where the two words do not
# share any common letters. If no two such words exist, return 0.
#
# Bitmask Insight:
#   Every word consists solely of English lowercase letters ('a' - 'z').
#   We can encode each word's character set into a 26-bit integer:
#     bit (ord(c) - ord('a')) = 1
#
#   Checking if two words share ANY common characters becomes an O(1)
#   bitwise operation:
#     words share NO characters ⟺ (mask1 & mask2) == 0
#
# Optimization:
#   Multiple words may produce the exact same bitmask (e.g., "ab" and "aab").
#   We only need to keep the MAXIMUM length for each distinct mask in a
#   hashmap `mask_to_max_len`. This drastically reduces pair comparisons.
#
# Time: O(N * L + U²)
#   where N = len(words), L = max word length, U = number of unique masks (U <= min(N, 2^26)).
# Space: O(U) <= O(N)
# ============================================================

from typing import List
from collections import defaultdict
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def max_product(words: List[str]) -> int:
    """
    Find max length(w1) * length(w2) such that w1 and w2 share no letters.

    >>> max_product(["abcw","baz","foo","bar","xtfn","abcdef"])
    16
    >>> max_product(["a","ab","abc","d","cd","bcd","abcd"])
    4
    >>> max_product(["a","aa","aaa","aaaa"])
    0
    """
    mask_to_len = defaultdict(int)

    # Step 1: Precompute bitmask for each word and retain maximum length for each mask
    for word in words:
        mask = 0
        for ch in word:
            mask |= 1 << (ord(ch) - ord('a'))
        mask_to_len[mask] = max(mask_to_len[mask], len(word))

    # Step 2: Compare all unique mask pairs
    max_prod = 0
    unique_masks = list(mask_to_len.keys())
    num_unique = len(unique_masks)

    for i in range(num_unique):
        m1 = unique_masks[i]
        len1 = mask_to_len[m1]
        for j in range(i + 1, num_unique):
            m2 = unique_masks[j]
            if (m1 & m2) == 0:
                prod = len1 * mask_to_len[m2]
                if prod > max_prod:
                    max_prod = prod

    return max_prod


if __name__ == "__main__":
    cases = [
        (["abcw", "baz", "foo", "bar", "xtfn", "abcdef"], 16),
        (["a", "ab", "abc", "d", "cd", "bcd", "abcd"], 4),
        (["a", "aa", "aaa", "aaaa"], 0),
        (["eae", "ea", "aaf", "bda", "fcf", "dc", "ac", "ce", "cefde", "dabae"], 15),
    ]

    print("=" * 60)
    print("LC 318 -- Maximum Product of Word Lengths")
    print("=" * 60)
    for words, exp in cases:
        r = max_product(words)
        status = "[OK]" if r == exp else "[FAIL]"
        print(f"  words={words[:4]}... -> {r} (exp={exp}) {status}")
