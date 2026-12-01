# ============================================================
# Course Schedule II  (LeetCode 210 - Medium)
# ============================================================
# Return the order to take courses, [] if impossible.
# = Topological sort (Kahn's BFS).
# See 03_Patterns/03_Topological_Sort/01_kahns.py
# Time: O(V+E)  Space: O(V+E)
# ============================================================

from collections import defaultdict, deque
from typing import List


def find_order(num_courses: int, prerequisites: List[List[int]]) -> List[int]:
    graph     = defaultdict(list)
    in_degree = [0] * num_courses

    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1

    queue = deque(c for c in range(num_courses) if in_degree[c] == 0)
    order = []

    while queue:
        course = queue.popleft()
        order.append(course)
        for nxt in graph[course]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)

    return order if len(order) == num_courses else []


if __name__ == "__main__":
    print(find_order(4, [[1,0],[2,0],[3,1],[3,2]]))   # [0,1,2,3] or [0,2,1,3]
    print(find_order(2, [[1,0],[0,1]]))                # [] — cycle
