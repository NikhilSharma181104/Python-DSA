# ============================================================
# Maximum XOR of Two Numbers in an Array  (LeetCode 421 - Medium)
# ============================================================
# Given integer array, find the maximum XOR of any two elements.
# nums = [3, 10, 5, 25, 2, 8]  →  28  (5 XOR 25 = 28)
#
# Brute force: O(n²) — check every pair.
# Bitwise Trie: O(32n) ≈ O(n) — insert all numbers, then for
# each number query max XOR.
#
# For each number, walk the trie choosing the OPPOSITE bit
# at each level to maximise the XOR result.
#
# 5  = 000...00101
# 25 = 000...11001
# XOR  000...11100 = 28
#
# At each bit: 5's bit is 0 → look for 1 in trie (25 has 1) → XOR bit = 1
# This greedily builds the maximum XOR bit by bit.
#
# Time: O(32n)  Space: O(32n)
# ============================================================

from typing import List


class BitTrieNode:
    __slots__ = ("children",)
    def __init__(self):
        self.children = [None, None]   # [0-branch, 1-branch]


class BitTrie:
    BITS = 31   # cover 32-bit non-negative integers (0 to 2^31)

    def __init__(self):
        self.root = BitTrieNode()

    def insert(self, num: int) -> None:
        node = self.root
        for i in range(self.BITS, -1, -1):   # MSB → LSB
            bit = (num >> i) & 1
            if not node.children[bit]:
                node.children[bit] = BitTrieNode()
            node = node.children[bit]

    def max_xor_with(self, num: int) -> int:
        """Return the maximum XOR achievable between num and any inserted number."""
        node = self.root
        xor  = 0
        for i in range(self.BITS, -1, -1):
            bit      = (num >> i) & 1
            opposite = 1 - bit
            if node.children[opposite]:
                xor |= (1 << i)            # this bit of XOR = 1
                node = node.children[opposite]
            else:
                node = node.children[bit]  # forced same bit, XOR = 0
        return xor


def find_maximum_xor(nums: List[int]) -> int:
    trie = BitTrie()
    for num in nums:
        trie.insert(num)

    return max(trie.max_xor_with(num) for num in nums)


# ----------------------------------------------------------
# Brute force for verification
# ----------------------------------------------------------
def find_maximum_xor_brute(nums: List[int]) -> int:
    max_xor = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            max_xor = max(max_xor, nums[i] ^ nums[j])
    return max_xor


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    test_cases = [
        [3, 10, 5, 25, 2, 8],    # 28  (5 XOR 25)
        [14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70],  # 127
        [0, 0],                   # 0
    ]
    for nums in test_cases:
        trie_ans  = find_maximum_xor(nums)
        brute_ans = find_maximum_xor_brute(nums)
        match = "✓" if trie_ans == brute_ans else "✗"
        print(f"  {nums[:5]}... → trie={trie_ans}, brute={brute_ans}  {match}")
