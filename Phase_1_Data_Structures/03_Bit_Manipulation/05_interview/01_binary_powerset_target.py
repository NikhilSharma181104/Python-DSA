# ============================================================
# Infosys Interview Question: Binary Power Set Target Matching
# ============================================================
# Problem Statement:
#   Given an integer `num`, convert it to its binary representation
#   (e.g., 11 -> "1011").
#   Generate the power set of all its binary digits:
#     {null, {1}, {0}, {1}, {1}, {1,0}, {0,1}, ..., {1,0,1,1}}
#
#   Each subset of bits forms a new binary number when concatenated
#   (e.g., subset {1, 0, 1} -> "101" which equals decimal 5).
#
#   Given a `target` integer, count the number of subsets whose
#   decimal value satisfies the condition (e.g., decimal_value == target).
#
# Key Insights:
#   1. Base Conversion:
#      - Integer to binary string: bin(num)[2:]
#      - Binary string to integer: int("".join(subset), 2)
#   2. Power Set Generation via Bit Masking:
#      - If binary string has length L, there are 2^L subsets.
#      - Iterate mask from 0 to 2^L - 1.
#      - If (mask >> i) & 1 == 1, pick bit_str[i].
#
# Time Complexity:  O(L * 2^L) where L = bit length (L <= 32)
# Space Complexity: O(L)
# ============================================================

from typing import List, Tuple
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def count_subsets_matching_target(num: int, target: int) -> int:
    """
    Count subsets of binary digits of `num` whose decimal value equals `target`.

    >>> count_subsets_matching_target(11, 5)
    2
    >>> count_subsets_matching_target(11, 3)
    4
    >>> count_subsets_matching_target(11, 11)
    1
    >>> count_subsets_matching_target(11, 99)
    0
    """
    # Step 1: Convert integer to binary string (strip '0b' prefix)
    bit_str = bin(num)[2:]
    L = len(bit_str)

    count = 0

    # Step 2: Iterate through all 2^L subsets using bitmasking
    for mask in range(1 << L):
        chars = [bit_str[i] for i in range(L) if (mask >> i) & 1]

        # Step 3: Evaluate decimal value of this subset
        if not chars:
            val = 0  # Empty subset evaluates to 0
        else:
            val = int("".join(chars), 2)

        # Step 4: Check if it satisfies the target condition
        if val == target:
            count += 1

    return count


def get_all_subsets_with_details(num: int) -> List[Tuple[int, str, int]]:
    """
    Helper function to inspect all 2^L subsets.
    Returns list of tuples: (mask, binary_string, decimal_value)
    """
    bit_str = bin(num)[2:]
    L = len(bit_str)
    subsets_info = []

    for mask in range(1 << L):
        chars = [bit_str[i] for i in range(L) if (mask >> i) & 1]
        binary_str = "".join(chars) if chars else "0"
        val = int(binary_str, 2)
        subsets_info.append((mask, binary_str, val))

    return subsets_info


if __name__ == "__main__":
    test_cases = [
        (11, 5),   # 11 -> '1011', target 5 ('101') -> count: 2
        (11, 3),   # 11 -> '1011', target 3 ('11' or '011') -> count: 4
        (11, 11),  # 11 -> '1011', target 11 ('1011') -> count: 1
        (11, 0),   # 11 -> '1011', target 0 (empty or '0') -> count: 2
        (5, 1),    # 5  -> '101',  target 1 ('1' or '01') -> count: 3
    ]

    print("=" * 65)
    print("Infosys Interview Question: Binary Power Set Target Matching")
    print("=" * 65)

    for num, target in test_cases:
        bit_str = bin(num)[2:]
        ans = count_subsets_matching_target(num, target)
        print(f"\nNumber: {num} (Binary: '{bit_str}'), Target: {target}")
        print(f"  Count of satisfying subsets: {ans}")

    # Detailed trace for num = 11, target = 5
    print("\n" + "=" * 65)
    print("Detailed Trace for num = 11 ('1011') and target = 5:")
    print("=" * 65)
    print(f"{'Mask (Binary)':<15} {'Indices':<12} {'Binary String':<15} {'Decimal':<10} {'Matches Target?'}")
    print("-" * 65)

    s = bin(11)[2:]
    L = len(s)
    for mask in range(1 << L):
        idx = [i for i in range(L) if (mask >> i) & 1]
        chars = [s[i] for i in idx]
        bin_rep = "".join(chars) if chars else "0"
        val = int(bin_rep, 2)
        match_str = "MATCH (5)" if val == 5 else ""
        mask_bin = format(mask, f"0{L}b")
        print(f"{mask_bin:<15} {str(idx):<12} {bin_rep:<15} {val:<10} {match_str}")

