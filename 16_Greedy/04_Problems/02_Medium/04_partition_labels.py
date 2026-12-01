# ============================================================
# Partition Labels  (LeetCode 763 - Medium)
# ============================================================
# Partition string s into as many parts as possible so that each
# letter appears in at most one part. Return list of part sizes.
#
# Greedy:
#   1. Record the LAST occurrence index of each character.
#   2. Scan left to right. Extend current partition end to
#      max(end, last[ch]) for each character seen.
#   3. When i == end: partition complete → record size.
#
# s = "ababcbacadefegdehijhklij"
#   last: a→8, b→5, c→7, d→14, e→15, f→11, g→13, h→19, i→22, j→23, k→20, l→21
#   i=0 a: end=max(0,8)=8
#   i=1 b: end=max(8,5)=8
#   i=2 a: end=8
#   ...
#   i=8 a: end=8, i==end → part size=8-0+1=9
#   Restart i=9, start=9
#   i=9  d: end=14
#   i=10 e: end=15
#   i=11 f: end=15
#   i=12 e: end=15
#   i=13 g: end=15
#   i=14 d: end=15
#   i=15 e: end=15, i==end → size=15-9+1=7
#   Restart i=16, start=16
#   i=16 h→19 i→22 j→23 k→20 l→21 → end=23, i==end → size=8
#   Answer: [9,7,8]
#
# Time: O(n)  Space: O(1) (at most 26 chars)
# ============================================================

from typing import List


def partition_labels(s: str) -> List[int]:
    """
    >>> partition_labels("ababcbacadefegdehijhklij")
    [9, 7, 8]
    >>> partition_labels("eccbbbbdec")
    [10]
    >>> partition_labels("a")
    [1]
    >>> partition_labels("ab")
    [1, 1]
    """
    last = {ch: i for i, ch in enumerate(s)}   # last occurrence of each char

    sizes = []
    start = end = 0

    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:                            # partition boundary reached
            sizes.append(end - start + 1)
            start = i + 1

    return sizes


# ----------------------------------------------------------
# Variant: return the actual partition strings
# ----------------------------------------------------------
def partition_labels_strings(s: str) -> List[str]:
    last  = {ch: i for i, ch in enumerate(s)}
    parts = []
    start = end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            parts.append(s[start:end+1])
            start = i + 1
    return parts


if __name__ == "__main__":
    cases = [
        ("ababcbacadefegdehijhklij", [9,7,8]),
        ("eccbbbbdec",               [10]),
        ("a",                        [1]),
        ("ab",                       [1,1]),
        ("caebd",                    [1,2,1,1]),
    ]
    for s, exp in cases:
        r = partition_labels(s)
        print(f"  '{s}' → {r}  {'✓' if r==exp else '✗'}")
        parts = partition_labels_strings(s)
        print(f"    parts: {parts}")
