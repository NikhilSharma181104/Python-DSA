# ============================================================
# Number of Provinces  (LeetCode 547 - Medium)
# ============================================================
# isConnected[i][j] = 1 means city i and j are directly connected.
# A province is a group of directly/indirectly connected cities.
# Return the number of provinces.
# = count of connected components in the graph.
#
# Time: O(n²·α(n))  Space: O(n)
# ============================================================

from typing import List


class UnionFind:
    def __init__(self, n: int):
        self.parent     = list(range(n))
        self.rank       = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> None:
        rx, ry = self.find(x), self.find(y)
        if rx == ry: return
        if self.rank[rx] < self.rank[ry]: rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]: self.rank[rx] += 1
        self.components -= 1


def find_circle_num(isConnected: List[List[int]]) -> int:
    n  = len(isConnected)
    uf = UnionFind(n)

    for i in range(n):
        for j in range(i + 1, n):
            if isConnected[i][j] == 1:
                uf.union(i, j)

    return uf.components


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print(find_circle_num([[1,1,0],[1,1,0],[0,0,1]]))   # 2
    print(find_circle_num([[1,0,0],[0,1,0],[0,0,1]]))   # 3
    print(find_circle_num([[1,1,1],[1,1,1],[1,1,1]]))   # 1
