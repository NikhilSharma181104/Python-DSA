# ============================================================
# Reorganize String  (LeetCode 767 - Medium)
# ============================================================
# Rearrange characters so no two adjacent characters are the same.
# Return any valid arrangement or "" if impossible.
#
# Greedy + Max-Heap:
#   At each step, pick the most frequent character that is NOT
#   the same as the last placed character.
#   Using a max-heap makes this efficient.
#
# Impossible when: max_freq > (n+1)//2
#   (The most frequent char would need adjacent slots.)
#
# s = "aab"
#   freq: a=2, b=1  max_freq=2  n=3  (3+1)//2=2 → possible
#   heap: [(-2,'a'),(-1,'b')]
#   step1: pop (-2,'a') → place 'a', push (-1,'b') if remaining
#          result='a', heap=[(-1,'a'),(-1,'b')]  (wait no — prev='a')
#   step2: pop (-1,'a')... but prev='a' → pop next: (-1,'b') → place 'b'
#          result='ab', push back unused (-1,'a')
#   step3: pop (-1,'a') ≠ prev='b' → place 'a'
#          result='aba'
#   Answer: "aba"
#
# Time: O(n log k) where k = distinct chars (≤26)
# Space: O(k)
# ============================================================

import heapq
from collections import Counter


def reorganize_string(s: str) -> str:
    """
    >>> reorganize_string("aab") in ("aba",)
    True
    >>> reorganize_string("aaab")
    ''
    >>> len(reorganize_string("aabbcc")) == 6
    True
    """
    freq = Counter(s)
    n    = len(s)

    # Impossible check
    if max(freq.values()) > (n + 1) // 2:
        return ""

    # Max-heap: negate frequencies
    heap = [(-f, ch) for ch, f in freq.items()]
    heapq.heapify(heap)

    result = []
    prev_f, prev_ch = 0, ""

    while heap:
        f, ch = heapq.heappop(heap)

        result.append(ch)
        # Push back the previous character (now available again)
        if prev_f < 0:
            heapq.heappush(heap, (prev_f, prev_ch))

        prev_f  = f + 1    # one less occurrence (remember: f is negative)
        prev_ch = ch

    return "".join(result)


def is_valid_reorganized(s: str) -> bool:
    """Check that no two adjacent characters are the same."""
    return all(s[i] != s[i-1] for i in range(1, len(s)))


if __name__ == "__main__":
    cases = [
        ("aab",       True),    # possible
        ("aaab",      False),   # impossible
        ("aabbcc",    True),
        ("vvvlo",     True),
        ("aaaaabc",   False),   # max_freq=5 > (7+1)/2=4
    ]
    for s, possible in cases:
        r = reorganize_string(s)
        if possible:
            valid = is_valid_reorganized(r) if r else False
            print(f"  '{s}' → '{r}'  valid={valid}  {'✓' if valid else '✗'}")
        else:
            print(f"  '{s}' → '{r}'  expected=''  {'✓' if r=='' else '✗'}")
