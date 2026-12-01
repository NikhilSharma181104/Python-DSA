# ============================================================
# Cycle Detection — Directed Graph
# ============================================================
# 3-color DFS: WHITE(unvisited) → GRAY(in stack) → BLACK(done)
# Back edge = visiting a GRAY node → cycle
# ============================================================

from collections import defaultdict, deque
from typing import List


WHITE, GRAY, BLACK = 0, 1, 2


def has_cycle_directed(n: int, edges: List) -> bool:
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)

    color = [WHITE] * n

    def dfs(node: int) -> bool:
        color[node] = GRAY
        for nbr in graph[node]:
            if color[nbr] == GRAY:     # back edge → cycle
                return True
            if color[nbr] == WHITE:
                if dfs(nbr):
                    return True
        color[node] = BLACK
        return False

    return any(dfs(i) for i in range(n) if color[i] == WHITE)


# ----------------------------------------------------------
# LeetCode 207: Course Schedule
# Can you finish all courses given prerequisites?
# Possible iff the directed graph has NO cycle.
# ----------------------------------------------------------
def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    graph = defaultdict(list)
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    color = [WHITE] * num_courses

    def dfs(node: int) -> bool:
        color[node] = GRAY
        for nbr in graph[node]:
            if color[nbr] == GRAY:
                return True    # cycle → can't finish
            if color[nbr] == WHITE and dfs(nbr):
                return True
        color[node] = BLACK
        return False

    return not any(dfs(i) for i in range(num_courses) if color[i] == WHITE)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    # Directed cycle: 0→1→2→0
    print(f"Directed cycle (0→1→2→0): {has_cycle_directed(3, [(0,1),(1,2),(2,0)])}")  # True
    # No cycle: 0→1→2
    print(f"No cycle (0→1→2):         {has_cycle_directed(3, [(0,1),(1,2)])}")        # False

    print(f"\nCourse Schedule [[1,0]]:         {can_finish(2, [[1,0]])}")         # True
    print(f"Course Schedule [[1,0],[0,1]]:   {can_finish(2, [[1,0],[0,1]])}")     # False (cycle)
    print(f"Course Schedule 4 courses:       {can_finish(4, [[1,0],[2,0],[3,1],[3,2]])}")  # True
