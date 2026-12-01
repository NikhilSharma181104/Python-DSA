# ============================================================
# Core Pattern 2: Bit Masking — Basics & Key Applications
# ============================================================
# An integer's binary bits act as a row of boolean flags (switches):
#   Bit i = 1 means item i is present.
#   Bit i = 0 means item i is absent.
#
# Core operations:
#   Check item i:       (mask >> i) & 1
#   Add item i:         mask | (1 << i)
#   Remove item i:      mask & ~(1 << i)
#   Toggle item i:      mask ^ (1 << i)
#   Count items:        mask.bit_count()
#   Set Union:          mask1 | mask2
#   Set Intersection:   mask1 & mask2
#   Set Difference:     mask1 & ~mask2
#   Symmetric Diff:     mask1 ^ mask2
#   Set Complement:     mask ^ ((1 << n) - 1)
#   Disjoint check:     (mask1 & mask2) == 0
#   Subset check:       (mask1 & mask2) == mask1
#   Smallest Element:   (mask & -mask).bit_length() - 1
#   Remove Smallest:    mask & (mask - 1)
#   Largest Element:    mask.bit_length() - 1
# ============================================================

from typing import List
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def show_bits(mask: int, n: int = 4) -> str:
    """Format mask as zero-padded binary string."""
    return format(mask, f'0{n}b')


# ----------------------------------------------------------
# 1. BitSet Class — A lightweight set using a single integer
# ----------------------------------------------------------
class BitSet:
    """
    Demonstrates how a single integer replaces Python's set()
    for an n-element universe (elements 0 to n-1).
    """

    def __init__(self, n: int):
        self.n    = n
        self.mask = 0

    def add(self, i: int) -> None:
        """Turn switch i ON."""
        self.mask |= (1 << i)

    def remove(self, i: int) -> None:
        """Turn switch i OFF."""
        self.mask &= ~(1 << i)

    def toggle(self, i: int) -> None:
        """Flip switch i (ON -> OFF, OFF -> ON)."""
        self.mask ^= (1 << i)

    def contains(self, i: int) -> bool:
        """Return True if switch i is ON."""
        return bool((self.mask >> i) & 1)

    def size(self) -> int:
        """Return number of items currently in the set."""
        return self.mask.bit_count()

    def union(self, other: "BitSet") -> int:
        """Combine items from both sets."""
        return self.mask | other.mask

    def intersection(self, other: "BitSet") -> int:
        """Items common to both sets."""
        return self.mask & other.mask

    def difference(self, other: "BitSet") -> int:
        """Items in self but not in other."""
        return self.mask & ~other.mask

    def symmetric_difference(self, other: "BitSet") -> int:
        """Items in self or other, but not both."""
        return self.mask ^ other.mask

    def complement(self) -> int:
        """Invert all elements within the universe."""
        return self.mask ^ ((1 << self.n) - 1)

    def min_element(self) -> int:
        """Index of the smallest element in the set (or -1 if empty)."""
        if self.mask == 0:
            return -1
        return (self.mask & -self.mask).bit_length() - 1

    def max_element(self) -> int:
        """Index of the largest element in the set (or -1 if empty)."""
        if self.mask == 0:
            return -1
        return self.mask.bit_length() - 1

    def is_subset_of(self, other: "BitSet") -> bool:
        """Return True if self is a subset of other."""
        return (self.mask & other.mask) == self.mask

    def is_disjoint_from(self, other: "BitSet") -> bool:
        """Return True if self and other share no common items."""
        return (self.mask & other.mask) == 0

    def elements(self) -> List[int]:
        """Decode the bitmask into a list of element indices."""
        return [i for i in range(self.n) if self.contains(i)]

    def __repr__(self) -> str:
        return f"BitSet({show_bits(self.mask, self.n)}) = {self.elements()}"


# ----------------------------------------------------------
# 2. LeetCode 78: Subsets (Medium) — Enumerate all 2ⁿ subsets
# ----------------------------------------------------------
# Given an integer array nums of unique elements, return all
# possible subsets (the power set).
#
# Key Insight:
#   An array of length n has exactly 2ⁿ subsets.
#   Looping mask from 0 to 2ⁿ - 1 covers every possible subset!
#   If bit i of mask is 1 -> include nums[i].
#
# Time:  O(n * 2ⁿ)
# Space: O(n * 2ⁿ) to store results
# ----------------------------------------------------------
def enumerate_subsets(nums: List[int]) -> List[List[int]]:
    """
    >>> enumerate_subsets([1, 2, 3])
    [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    """
    n = len(nums)
    result = []
    for mask in range(1 << n):  # 1 << n equals 2^n (0 to 7)
        subset = [nums[i] for i in range(n) if (mask >> i) & 1]
        result.append(subset)
    return result


# ----------------------------------------------------------
# 3. LeetCode 318: Maximum Product of Word Lengths (Medium)
# ----------------------------------------------------------
# Given words, find max len(w1) * len(w2) where w1 and w2 share NO letters.
#
# Key Insight:
#   Lowercase letters 'a'-'z' (26 letters) fit in a 26-bit integer.
#   For each word, turn ON bit (ord(ch) - ord('a')).
#   Two words share no letters ⟺ (mask1 & mask2) == 0 in O(1)!
#
# Time:  O(N * L + N²) where N = len(words), L = avg word length
# Space: O(N)
# ----------------------------------------------------------
def max_product_word_lengths(words: List[str]) -> int:
    """
    >>> max_product_word_lengths(["abcw","baz","foo","bar","xtfn","abcdef"])
    16
    >>> max_product_word_lengths(["a","ab","abc","d","cd","bcd","abcd"])
    4
    >>> max_product_word_lengths(["a","aa","aaa","aaaa"])
    0
    """
    n = len(words)
    masks = [0] * n

    for i, word in enumerate(words):
        for ch in word:
            masks[i] |= 1 << (ord(ch) - ord('a'))

    best = 0
    for i in range(n):
        for j in range(i + 1, n):
            if masks[i] & masks[j] == 0:  # O(1) character disjointness check!
                best = max(best, len(words[i]) * len(words[j]))
    return best


# ----------------------------------------------------------
# 4. LeetCode 266: Palindrome Permutation (Easy)
# ----------------------------------------------------------
# Determine if a permutation of string s could form a palindrome.
#
# Key Insight:
#   A palindrome can have AT MOST ONE character with an odd frequency.
#   Toggle bit on each character: mask ^= (1 << (ord(c) - ord('a'))).
#   Even counts cancel to 0; odd counts stay 1.
#   Can form palindrome ⟺ mask.bit_count() <= 1.
#
# Time:  O(L) where L = len(s)
# Space: O(1)
# ----------------------------------------------------------
def can_permute_palindrome(s: str) -> bool:
    """
    >>> can_permute_palindrome("code")
    False
    >>> can_permute_palindrome("aab")
    True
    >>> can_permute_palindrome("carerac")
    True
    """
    mask = 0
    for ch in s:
        mask ^= 1 << (ord(ch) - ord('a'))
    return mask.bit_count() <= 1


# ----------------------------------------------------------
# 5. Enumerate All Subsets of a Given Mask  O(2^k)
# ----------------------------------------------------------
# Given a mask, iterate through all of its non-empty submasks.
# Formula: sub = (sub - 1) & mask
# ----------------------------------------------------------
def subsets_of_mask(mask: int) -> List[int]:
    """
    Enumerate all submasks of `mask` in descending order (including 0).
    >>> subsets_of_mask(0b0110)
    [6, 4, 2, 0]
    """
    result = []
    sub = mask
    while sub:
        result.append(sub)
        sub = (sub - 1) & mask
    result.append(0)  # Empty set
    return result


# ----------------------------------------------------------
# Driver & Verification
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 60)
    print("1. BitSet Demo  (n=4 elements: 0:Apple, 1:Banana, 2:Cherry, 3:Date)")
    print("=" * 60)
    s = BitSet(4)
    s.add(0)
    s.add(1)
    s.add(3)
    print(f"  After add(0, 1, 3):    {s}")
    s.remove(1)
    print(f"  After remove(1):       {s}")
    s.toggle(2)
    print(f"  After toggle(2):       {s}")
    print(f"  contains(0) -> {s.contains(0)} | contains(1) -> {s.contains(1)}")
    print(f"  size()      -> {s.size()} elements")
    print(f"  min_element -> index {s.min_element()} | max_element -> index {s.max_element()}")
    print(f"  complement  -> {show_bits(s.complement(), 4)} (elements: {[i for i in range(4) if (s.complement() >> i) & 1]})")

    # Subset & Disjoint checks
    s2 = BitSet(4)
    s2.add(0)
    print(f"\n  s  = {s}")
    print(f"  s2 = {s2}")
    print(f"  s2.is_subset_of(s)    -> {s2.is_subset_of(s)} (True)")
    print(f"  s.is_disjoint_from(s2)-> {s.is_disjoint_from(s2)} (False, share 0)")
    print(f"  s.symmetric_diff(s2)  -> {show_bits(s.symmetric_difference(s2), 4)}")

    print("\n" + "=" * 60)
    print("2. LC 78 — Subsets (Power Set Enumeration)")
    print("=" * 60)
    items = [1, 2, 3]
    subs = enumerate_subsets(items)
    print(f"  Subsets of {items} (Total: {len(subs)}):")
    for i, sub in enumerate(subs):
        print(f"    mask={show_bits(i, 3)} -> {sub}")

    print("\n" + "=" * 60)
    print("3. LC 318 — Maximum Product of Word Lengths")
    print("=" * 60)
    cases_318 = [
        (["abcw", "baz", "foo", "bar", "xtfn", "abcdef"], 16),
        (["a", "ab", "abc", "d", "cd", "bcd", "abcd"], 4),
        (["a", "aa", "aaa", "aaaa"], 0),
    ]
    for words, exp in cases_318:
        r = max_product_word_lengths(words)
        print(f"  words={words[:4]}... -> {r}  {'[OK]' if r == exp else '[FAIL]'}")

    print("\n" + "=" * 60)
    print("4. LC 266 — Palindrome Permutation")
    print("=" * 60)
    cases_266 = [
        ("code", False),
        ("aab", True),
        ("carerac", True),
    ]
    for s_val, exp in cases_266:
        r = can_permute_palindrome(s_val)
        print(f"  '{s_val}' can form palindrome? -> {r}  {'[OK]' if r == exp else '[FAIL]'}")

    print("\n" + "=" * 60)
    print("5. Subsets of Mask 0b0110 (elements 1 and 2)")
    print("=" * 60)
    for sub in subsets_of_mask(0b0110):
        print(f"  mask={show_bits(sub, 4)} -> elements {[i for i in range(4) if (sub >> i) & 1]}")
