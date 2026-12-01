# ============================================================
# Kahn's Algorithm — BFS Topological Sort
# ============================================================
# Process nodes with in-degree 0 first (nothing blocks them).
# Decrement in-degrees as we process — cascade to unblocked nodes.
# If not all nodes processed → cycle exists.
# ============================================================

from collections import defaultdict, deque
from typing import List


def topological_sort_kahn(n: int, edges: List) -> List[int]:
    """
    n: number of vertices (0-indexed)
    edges: list of (u, v) meaning u must come before v
    Returns topo order, or [] if cycle detected.
    """
    graph     = defaultdict(list)
    in_degree = [0] * n

    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1

    # Start with all zero-in-degree nodes
    queue = deque(v for v in range(n) if in_degree[v] == 0)
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for nbr in graph[node]:
            in_degree[nbr] -= 1
            if in_degree[nbr] == 0:
                queue.append(nbr)

    return order if len(order) == n else []   # [] means cycle


# ----------------------------------------------------------
# LeetCode 210: Course Schedule II
# Return the order to take courses, or [] if impossible.
# ----------------------------------------------------------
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
        for next_course in graph[course]:
            in_degree[next_course] -= 1
            if in_degree[next_course] == 0:
                queue.append(next_course)

    return order if len(order) == num_courses else []


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    # DAG: 5→2, 5→0, 4→0, 4→1, 2→3, 3→1
    edges = [(5,2),(5,0),(4,0),(4,1),(2,3),(3,1)]
    print("Topo order:", topological_sort_kahn(6, edges))
    # e.g. [4, 5, 0, 2, 3, 1]

    # Cycle: 0→1→0
    print("Cycle graph:", topological_sort_kahn(2, [(0,1),(1,0)]))  # []

    print("\nCourse Schedule II:")
    print(find_order(4, [[1,0],[2,0],[3,1],[3,2]]))  # [0,1,2,3] or [0,2,1,3]
    print(find_order(2, [[1,0],[0,1]]))               # [] (cycle)
