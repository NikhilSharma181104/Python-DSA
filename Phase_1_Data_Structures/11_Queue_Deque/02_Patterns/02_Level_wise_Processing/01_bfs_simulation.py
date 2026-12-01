"""
BFS on Graph — Level-wise Processing
Adjacency list graph pe BFS karo.

Shortest path (unweighted graph):
  Start node se har node ka minimum distance.

Input:
  graph = {
      0: [1, 2],
      1: [0, 3, 4],
      2: [0, 5],
      3: [1],
      4: [1],
      5: [2]
  }
  start = 0

Output:
  distances = {0:0, 1:1, 2:1, 3:2, 4:2, 5:2}

Time: O(V + E), Space: O(V)
"""

from collections import deque

# ============================================
# BFS — LEVEL BY LEVEL
# ============================================

def bfs(graph, start):
    """
    Queue se nodes ko level-by-level process karo.
    visited set se revisit avoid karo.

    Time: O(V + E), Space: O(V)
    """
    visited = {start}
    queue = deque([start])
    levels = []

    while queue:
        level_size = len(queue)   # is level ke kitne nodes hain
        current_level = []

        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        levels.append(current_level)

    return levels


def bfs_distances(graph, start):
    """
    Har node ka shortest distance from start.
    Time: O(V + E), Space: O(V)
    """
    dist = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)

    return dist


# ============================================
# TRACE
# ============================================

print("--- BFS Trace ---")
graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1],
    5: [2]
}

visited = {0}
queue = deque([0])
step = 0
while queue:
    node = queue.popleft()
    print(f"  step {step}: visit {node}, queue={list(queue)}", end="")
    neighbors_added = []
    for nb in graph[node]:
        if nb not in visited:
            visited.add(nb)
            queue.append(nb)
            neighbors_added.append(nb)
    if neighbors_added:
        print(f" → enqueue {neighbors_added}", end="")
    print()
    step += 1


# ============================================
# TESTS
# ============================================

print("\n--- BFS Level-wise ---")
levels = bfs(graph, 0)
for i, lvl in enumerate(levels):
    print(f"  Level {i}: {lvl}")

print("\n--- BFS Distances from node 0 ---")
dist = bfs_distances(graph, 0)
print(dist)   # {0:0, 1:1, 2:1, 3:2, 4:2, 5:2}
