# ============================================================
# Find Center of Star Graph  (LeetCode 1791 - Easy)
# ============================================================
# A star graph has one center node connected to all others.
# The center appears in every edge.
# Check the first two edges — the common node is the center.
#
# Time: O(1)  Space: O(1)
# ============================================================

from typing import List


def find_center(edges: List[List[int]]) -> int:
    # The center appears in both edge[0] and edge[1]
    a, b = edges[0]
    c, d = edges[1]
    return a if a == c or a == d else b


if __name__ == "__main__":
    print(find_center([[1,2],[2,3],[4,2]]))   # 2
    print(find_center([[1,2],[5,1],[1,3]]))   # 1
