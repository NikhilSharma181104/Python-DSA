# ============================================================
# Course Schedule  (LeetCode 207 - Medium)
# ============================================================
# Can you finish all courses given prerequisites?
# = Detect cycle in directed graph.
# See 03_Patterns/02_Cycle_Detection/02_cycle_directed.py
# Time: O(V+E)  Space: O(V+E)
# ============================================================

from collections import defaultdict
from typing import List


def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    graph = defaultdict(list)
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * num_courses

    def dfs(node: int) -> bool:
        color[node] = GRAY
        for nbr in graph[node]:
            if color[nbr] == GRAY:   return True   # cycle
            if color[nbr] == WHITE and dfs(nbr): return True
        color[node] = BLACK
        return False

    return not any(dfs(i) for i in range(num_courses) if color[i] == WHITE)


if __name__ == "__main__":
    print(can_finish(2, [[1,0]]))         # True
    print(can_finish(2, [[1,0],[0,1]]))   # False (cycle)
