# ============================================================
# Maximum XOR of Two Numbers in an Array  (LeetCode 421 - Medium/Hard)
# ============================================================
# See 03_Patterns/02_Bitwise_Trie/01_max_xor_two_numbers.py
# ============================================================

from typing import List


class BitTrieNode:
    __slots__ = ("children",)
    def __init__(self):
        self.children = [None, None]


def find_maximum_xor(nums: List[int]) -> int:
    root = BitTrieNode()

    def insert(num):
        node = root
        for i in range(31, -1, -1):
            bit = (num >> i) & 1
            if not node.children[bit]:
                node.children[bit] = BitTrieNode()
            node = node.children[bit]

    def max_xor(num):
        node = root
        xor  = 0
        for i in range(31, -1, -1):
            bit = (num >> i) & 1
            opp = 1 - bit
            if node.children[opp]:
                xor |= (1 << i)
                node = node.children[opp]
            else:
                node = node.children[bit]
        return xor

    for n in nums:
        insert(n)
    return max(max_xor(n) for n in nums)


if __name__ == "__main__":
    print(find_maximum_xor([3, 10, 5, 25, 2, 8]))   # 28
    print(find_maximum_xor([0, 0]))                   # 0
