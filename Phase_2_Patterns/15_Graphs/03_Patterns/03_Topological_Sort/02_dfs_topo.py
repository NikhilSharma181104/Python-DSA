# ============================================================
# DFS-Based Topological Sort
# ============================================================
# Run DFS; after ALL descendants of a node are processed,
# push the node onto a stack. Reverse stack = topo order.
#
# Why reverse? A node is pushed only after everything it
# points to is already pushed → it naturally ends up before
# its dependencies when reversed.
#
# Used for: Alien Dictionary (LC 269), dependency resolution
# ============================================================

from collections import defaultdict
from typing import List


def topological_sort_dfs(n: int, edges: List) -> List[int]:
    """
    Returns topo order using DFS post-order.
    Returns [] if a cycle is detected (3-color).
    """
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * n
    stack = []
    cycle_found = [False]

    def dfs(node: int) -> None:
        if cycle_found[0]:
            return
        color[node] = GRAY
        for nbr in graph[node]:
            if color[nbr] == GRAY:
                cycle_found[0] = True
                return
            if color[nbr] == WHITE:
                dfs(nbr)
        color[node] = BLACK
        stack.append(node)   # push AFTER all descendants

    for node in range(n):
        if color[node] == WHITE:
            dfs(node)

    if cycle_found[0]:
        return []
    return stack[::-1]   # reverse = topo order


# ----------------------------------------------------------
# Alien Dictionary  (LeetCode 269 - Hard)
# ----------------------------------------------------------
# Given sorted alien words, derive the character ordering.
# Compare adjacent words pairwise → extract directed edges.
# Run DFS topo sort on those edges.
# ----------------------------------------------------------
def alien_order(words: List[str]) -> str:
    # All unique characters
    adj   = {c: [] for word in words for c in word}
    cycle = [False]

    # Build graph by comparing adjacent words
    for i in range(len(words) - 1):
        w1, w2 = words[i], words[i + 1]
        min_len = min(len(w1), len(w2))
        # Edge case: w2 is prefix of w1 → invalid
        if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
            return ""
        for j in range(min_len):
            if w1[j] != w2[j]:
                adj[w1[j]].append(w2[j])
                break

    WHITE, GRAY, BLACK = 0, 1, 2
    color = {c: WHITE for c in adj}
    result = []

    def dfs(c: str) -> bool:
        color[c] = GRAY
        for nbr in adj[c]:
            if color[nbr] == GRAY:
                return True   # cycle
            if color[nbr] == WHITE and dfs(nbr):
                return True
        color[c] = BLACK
        result.append(c)
        return False

    for c in adj:
        if color[c] == WHITE and dfs(c):
            return ""   # cycle detected

    return "".join(result[::-1])


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    edges = [(5,2),(5,0),(4,0),(4,1),(2,3),(3,1)]
    print("DFS topo:", topological_sort_dfs(6, edges))
    # e.g. [5, 4, 2, 3, 1, 0]

    print("\nAlien Dictionary:")
    print(alien_order(["wrt","wrf","er","ett","rftt"]))   # "wertf"
    print(alien_order(["z","x"]))                          # "zx"
    print(alien_order(["z","x","z"]))                      # "" (cycle)
