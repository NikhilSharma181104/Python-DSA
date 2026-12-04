# ============================================================
# Maximum XOR With an Element From Array  (LeetCode 1707 - Hard)
# ============================================================
# queries[i] = [xi, mi]. For each query, find the maximum
# (xi XOR nums[j]) for any nums[j] <= mi. Return -1 if no
# such element exists.
#
# Offline approach:
#   Sort nums and queries by their limit/mi values.
#   Process queries in increasing mi order.
#   Before answering query i, insert all nums[j] <= mi into a trie.
#   Then query the trie for max XOR with xi.
#
# This way each num is inserted at most once -> O((n+q) log max).
#
# nums=[0,1,2,3,4], queries=[[3,1],[1,3],[5,6]]:
#   Sort queries by mi: [[3,1,0],[1,3,1],[5,6,2]]
#   mi=1: insert nums 0,1 -> query XOR(3,trie) = 3^0=3 or 3^1=2 -> max=3
#   mi=3: insert nums 2,3 -> query XOR(1,trie) = 1^2=3 or 1^3=2 -> max=3
#   mi=6: insert nums 4   -> query XOR(5,trie) = 5^2=7 -> max=7
#   Answer: [3,3,7] [OK]
#
# Time: O((n+q) log maxVal)  Space: O(n log maxVal)
# ============================================================

from typing import List


def maximize_xor(nums: List[int], queries: List[List[int]]) -> List[int]:
    """
    >>> maximize_xor([0,1,2,3,4],[[3,1],[1,3],[5,6]])
    [3, 3, 7]
    >>> maximize_xor([5,2,4,6,6,3],[[12,4],[8,1],[6,3]])
    [15, -1, 5]
    """
    nums.sort()
    # Attach original index to each query for result placement
    indexed_q = sorted(enumerate(queries), key=lambda x: x[1][1])

    # Trie as array of [left_child, right_child] nodes
    trie  = [[-1, -1]]
    BITS  = 30

    def insert(n: int) -> None:
        node = 0
        for i in range(BITS, -1, -1):
            bit = (n >> i) & 1
            if trie[node][bit] == -1:
                trie.append([-1, -1])
                trie[node][bit] = len(trie) - 1
            node = trie[node][bit]

    def query_max_xor(n: int) -> int:
        node    = 0
        cur_xor = 0
        for i in range(BITS, -1, -1):
            bit      = (n >> i) & 1
            opposite = 1 - bit
            if trie[node][opposite] != -1:
                cur_xor |= (1 << i)
                node     = trie[node][opposite]
            else:
                node = trie[node][bit]
        return cur_xor

    ans  = [-1] * len(queries)
    ni   = 0   # pointer into sorted nums

    for orig_i, (xi, mi) in indexed_q:
        # Insert all nums <= mi
        while ni < len(nums) and nums[ni] <= mi:
            insert(nums[ni])
            ni += 1
        if trie[0] != [-1, -1] or any(c != -1 for c in trie[0]):
            ans[orig_i] = query_max_xor(xi)

    return ans


if __name__ == "__main__":
    cases = [
        ([0,1,2,3,4], [[3,1],[1,3],[5,6]], [3,3,7]),
        ([5,2,4,6,6,3], [[12,4],[8,1],[6,3]], [15,-1,5]),
    ]
    for nums, queries, exp in cases:
        r = maximize_xor(nums[:], [q[:] for q in queries])
        print(f"  nums={nums}")
        print(f"  queries={queries}")
        print(f"  -> {r}  {'[OK]' if r==exp else '[FAIL]'}\n")
