# ============================================================
# Is Graph Bipartite?  (LeetCode 785 - Medium)
# ============================================================
# Given adjacency list, return True if graph is bipartite.
# Try to 2-color with BFS: if two adjacent nodes get the same
# color, the graph is NOT bipartite.
#
# graph = [[1,3],[0,2],[1,3],[0,2]]
#   0 - 1 - 2 - 3 - 0   (even cycle → bipartite)
#   Color: 0→0, 1→1, 2→0, 3→1  ✓
#
# graph = [[1,2,3],[0,2],[0,1,3],[0,2]]
#   Contains triangle 0-1-2 → NOT bipartite
#
# Time: O(V+E)  Space: O(V)
# ============================================================

from collections import deque
from typing import List


def is_bipartite(graph: List[List[int]]) -> bool:
    n     = len(graph)
    color = [-1] * n   # -1 = uncolored

    for start in range(n):
        if color[start] != -1:
            continue   # already colored by a previous BFS

        # BFS 2-coloring
        queue = deque([start])
        color[start] = 0

        while queue:
            node = queue.popleft()
            for nbr in graph[node]:
                if color[nbr] == -1:
                    color[nbr] = 1 - color[node]   # opposite color
                    queue.append(nbr)
                elif color[nbr] == color[node]:
                    return False   # same color on an edge → not bipartite

    return True


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    # Even cycle — bipartite
    print(is_bipartite([[1,3],[0,2],[1,3],[0,2]]))        # True
    # Triangle — not bipartite
    print(is_bipartite([[1,2,3],[0,2],[0,1,3],[0,2]]))    # False
    # Disconnected bipartite
    print(is_bipartite([[1],[0],[3],[2]]))                 # True
