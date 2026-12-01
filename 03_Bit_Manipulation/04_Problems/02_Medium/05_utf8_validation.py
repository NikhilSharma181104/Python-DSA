# ============================================================
# UTF-8 Validation  (LeetCode 393 - Medium)
# ============================================================
# Given a list of integers (each representing 1 byte = 8 bits),
# determine if they form a valid UTF-8 encoding.
#
# UTF-8 rules (1-4 bytes per character):
#   1-byte:  0xxxxxxx         (0xxx xxxx)
#   2-byte:  110xxxxx 10xxxxxx
#   3-byte:  1110xxxx 10xxxxxx 10xxxxxx
#   4-byte:  11110xxx 10xxxxxx 10xxxxxx 10xxxxxx
#   Continuation byte:  10xxxxxx  (starts with 10)
#
# Approach: for each byte, determine how many continuation bytes
# follow it. Verify each continuation byte starts with 10.
#
# data=[197,130,1]:
#   197=11000101 -> 2-byte: need 1 continuation
#   130=10000010 -> starts with 10 [OK] (continuation)
#     1=00000001 -> 1-byte [OK]
#   -> True
#
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List


def valid_utf8(data: List[int]) -> bool:
    """
    >>> valid_utf8([197,130,1])
    True
    >>> valid_utf8([235,140,4])
    False
    >>> valid_utf8([0])
    True
    >>> valid_utf8([250,145,145,145,145])
    False
    """
    i = 0
    while i < len(data):
        byte = data[i] & 0xFF   # only lower 8 bits matter

        # Determine number of bytes in this UTF-8 character
        if   (byte >> 7) == 0b0:       n_bytes = 1   # 0xxxxxxx
        elif (byte >> 5) == 0b110:     n_bytes = 2   # 110xxxxx
        elif (byte >> 4) == 0b1110:    n_bytes = 3   # 1110xxxx
        elif (byte >> 3) == 0b11110:   n_bytes = 4   # 11110xxx
        else:
            return False   # invalid leading byte

        # Check all continuation bytes
        for j in range(1, n_bytes):
            if i + j >= len(data):
                return False
            cont = data[i + j] & 0xFF
            if (cont >> 6) != 0b10:    # must start with 10
                return False

        i += n_bytes

    return True


if __name__ == "__main__":
    cases = [
        ([197,130,1],           True),
        ([235,140,4],           False),
        ([0],                   True),
        ([250,145,145,145,145], False),
        ([240,162,138,147],     True),   # 4-byte valid
        ([145],                 False),  # continuation byte alone
    ]
    for data, exp in cases:
        r = valid_utf8(data)
        print(f"  {data} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")
