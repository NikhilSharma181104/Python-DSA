# ============================================================
# Palindrome Partitioning
# ============================================================
# Given string s, partition it so that EVERY substring is
# a palindrome. Return all such partitions.
#
# s = "aab"
#
# Decision tree:
#          "aab"
#         /     \
#      "a"      (not palindrome "aa" at start? — wait)
#      /   \
#   "a"    "ab"(not palindrome, skip)
#   /
#  "b"
# Result: [["a","a","b"]]   and  [["aa","b"]]
#
# At each position, try every prefix — if it's a palindrome,
# recurse on the remainder. Backtrack if no valid partition.
#
# Time:  O(2^n * n)  — 2^n partitions, O(n) palindrome check
# Space: O(n)        — recursion depth
# ============================================================

from typing import List


def partition(s: str) -> List[List[str]]:
    result = []

    def is_palindrome(sub: str) -> bool:
        return sub == sub[::-1]

    def backtrack(start: int, current: List[str]) -> None:
        if start == len(s):
            result.append(current[:])
            return

        for end in range(start + 1, len(s) + 1):
            substring = s[start:end]
            if is_palindrome(substring):
                current.append(substring)       # CHOOSE
                backtrack(end, current)          # EXPLORE
                current.pop()                   # UNCHOOSE

    backtrack(0, [])
    return result


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print('partition("aab"):')
    for p in partition("aab"):
        print(" ", p)
    # ["a","a","b"]
    # ["aa","b"]

    print('\npartition("racecar"):')
    for p in partition("racecar"):
        print(" ", p)
