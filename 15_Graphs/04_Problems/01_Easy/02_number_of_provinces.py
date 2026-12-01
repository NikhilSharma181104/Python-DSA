# ============================================================
# Number of Provinces  (LeetCode 547 - Medium tagged Easy here)
# ============================================================
# isConnected matrix — count connected components via DFS.
# Time: O(n²)  Space: O(n)
# ============================================================

from typing import List


def find_circle_num(isConnected: List[List[int]]) -> int:
    n       = len(isConnected)
    visited = set()
    count   = 0

    def dfs(i: int) -> None:
        visited.add(i)
        for j in range(n):
            if isConnected[i][j] == 1 and j not in visited:
                dfs(j)

    for i in range(n):
        if i not in visited:
            dfs(i)
            count += 1

    return count


if __name__ == "__main__":
    print(find_circle_num([[1,1,0],[1,1,0],[0,0,1]]))   # 2
    print(find_circle_num([[1,0,0],[0,1,0],[0,0,1]]))   # 3
