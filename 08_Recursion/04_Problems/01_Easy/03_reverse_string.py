# ============================================================
# Reverse String  (LeetCode 344 - Easy)
# ============================================================
# Reverse a char array in-place using recursion.
# Two pointers (lo, hi) moving inward — swap, then recurse.
# ============================================================
from typing import List


def reverse_string(s: List[str]) -> None:
    def helper(lo: int, hi: int) -> None:
        if lo >= hi:
            return
        s[lo], s[hi] = s[hi], s[lo]
        helper(lo + 1, hi - 1)

    helper(0, len(s) - 1)


if __name__ == "__main__":
    s = list("hello")
    reverse_string(s)
    print("".join(s))   # "olleh"
