# ============================================================
# Alien Dictionary  (LeetCode 269 - Hard)
# ============================================================
# Given sorted alien words, return the character ordering.
# Compare adjacent word pairs → directed edges → DFS topo sort.
# See 03_Patterns/03_Topological_Sort/02_dfs_topo.py
# Time: O(C) C=total chars  Space: O(1) max 26 chars
# ============================================================

from typing import List


def alien_order(words: List[str]) -> str:
    adj   = {c: [] for word in words for c in word}

    for i in range(len(words) - 1):
        w1, w2  = words[i], words[i+1]
        min_len = min(len(w1), len(w2))
        if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
            return ""   # invalid: longer word is prefix of shorter
        for j in range(min_len):
            if w1[j] != w2[j]:
                adj[w1[j]].append(w2[j])
                break

    WHITE, GRAY, BLACK = 0, 1, 2
    color  = {c: WHITE for c in adj}
    result = []

    def dfs(c: str) -> bool:
        color[c] = GRAY
        for nbr in adj[c]:
            if color[nbr] == GRAY:         return True   # cycle
            if color[nbr] == WHITE and dfs(nbr): return True
        color[c] = BLACK
        result.append(c)
        return False

    for c in adj:
        if color[c] == WHITE and dfs(c):
            return ""

    return "".join(result[::-1])


if __name__ == "__main__":
    print(alien_order(["wrt","wrf","er","ett","rftt"]))   # "wertf"
    print(alien_order(["z","x"]))                          # "zx"
    print(alien_order(["z","x","z"]))                      # "" (cycle)
    print(alien_order(["abc","ab"]))                       # "" (invalid prefix)
