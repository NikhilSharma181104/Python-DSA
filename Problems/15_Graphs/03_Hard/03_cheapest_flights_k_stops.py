# ============================================================
# Cheapest Flights Within K Stops  (LeetCode 787 - Medium/Hard)
# ============================================================
# Bellman-Ford with exactly k+1 relaxation passes.
# See 03_Patterns/04_Shortest_Path/02_bellman_problems.py
# Time: O(k * E)  Space: O(V)
# ============================================================

from typing import List


def find_cheapest_price(n: int, flights: List[List[int]],
                        src: int, dst: int, k: int) -> int:
    dist = [float("inf")] * n
    dist[src] = 0

    for _ in range(k + 1):
        temp = dist[:]   # snapshot — prevent using >1 edge per pass
        for u, v, w in flights:
            if dist[u] != float("inf") and dist[u] + w < temp[v]:
                temp[v] = dist[u] + w
        dist = temp

    return dist[dst] if dist[dst] < float("inf") else -1


if __name__ == "__main__":
    flights = [[0,1,100],[1,2,100],[0,2,500]]
    print(find_cheapest_price(3, flights, 0, 2, 1))   # 200  (0→1→2)
    print(find_cheapest_price(3, flights, 0, 2, 0))   # 500  (0→2 direct)

    flights2 = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]
    print(find_cheapest_price(4, flights2, 0, 3, 1))  # 700  (0→1→3)
