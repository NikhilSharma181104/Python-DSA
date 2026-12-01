# ============================================================
# Maximum XOR With an Element From Array  (LeetCode 1707 - Hard)
# ============================================================
# Given nums and queries = [[xi, mi], ...]:
# For each query find max(xi XOR nums[j]) where nums[j] <= mi.
# Return -1 if no such nums[j] exists.
#
# Key challenge: constraint nums[j] <= mi.
# Naively rebuild trie per query → O(n * q) too slow.
#
# Offline approach (sort + bitwise trie):
#   1. Sort nums ascending.
#   2. Sort queries by mi ascending.
#   3. Use a pointer: for each query mi, insert all nums <= mi
#      into the trie, then query max XOR.
#   4. This way each num is inserted once → O((n+q) * 32).
#
# queries = [[0,1],[1,2],[3,5]], nums = [0,1,2,3,4]
#   query [0,1]: nums<=1={0,1}, max XOR with 0 → 0 XOR 1 = 1
#   query [1,2]: nums<=2={0,1,2}, max XOR with 1 → 1 XOR 2 = 3
#   query [3,5]: nums<=5={0,1,2,3,4}, max XOR with 3 → 3 XOR 4 = 7
#
# Time: O((n + q) * 32)   Space: O(n * 32)
# ============================================================

from typing import List


class BitTrieNode:
    __slots__ = ("children",)
    def __init__(self):
        self.children = [None, None]


class BitTrie:
    BITS = 30   # nums up to 10^9 < 2^30

    def __init__(self):
        self.root = BitTrieNode()

    def insert(self, num: int) -> None:
        node = self.root
        for i in range(self.BITS, -1, -1):
            bit = (num >> i) & 1
            if not node.children[bit]:
                node.children[bit] = BitTrieNode()
            node = node.children[bit]

    def max_xor_with(self, num: int) -> int:
        node = self.root
        xor  = 0
        for i in range(self.BITS, -1, -1):
            bit      = (num >> i) & 1
            opposite = 1 - bit
            if node.children[opposite]:
                xor |= (1 << i)
                node = node.children[opposite]
            else:
                if node.children[bit]:
                    node = node.children[bit]
                else:
                    return -1   # trie is empty
        return xor

    def is_empty(self) -> bool:
        return not any(self.root.children)


def maximize_xor(nums: List[int], queries: List[List[int]]) -> List[int]:
    nums.sort()
    # Attach original index to preserve output order
    indexed_queries = sorted(enumerate(queries), key=lambda x: x[1][1])

    trie    = BitTrie()
    ans     = [-1] * len(queries)
    ptr     = 0

    for original_idx, (xi, mi) in indexed_queries:
        # Insert all nums <= mi
        while ptr < len(nums) and nums[ptr] <= mi:
            trie.insert(nums[ptr])
            ptr += 1

        if trie.is_empty():
            ans[original_idx] = -1
        else:
            ans[original_idx] = trie.max_xor_with(xi)

    return ans


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    nums    = [0, 1, 2, 3, 4]
    queries = [[3, 1], [1, 3], [5, 6]]
    print(maximize_xor(nums, queries))   # [3, 3, 7]

    nums2    = [5, 2, 4, 6, 6, 3]
    queries2 = [[12, 4], [8, 1], [6, 3]]
    print(maximize_xor(nums2, queries2))  # [15, -1, 5]
