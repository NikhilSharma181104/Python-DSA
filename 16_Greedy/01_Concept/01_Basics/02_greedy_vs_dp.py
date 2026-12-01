# ============================================================
# Greedy vs DP — Side by Side Comparison
# ============================================================
# Same problem solved both ways to show the difference.
# ============================================================

from typing import List


# ----------------------------------------------------------
# Problem 1: Activity Selection
# ----------------------------------------------------------
# Greedy: sort by end time, always pick earliest ending  O(n log n)
# DP:     dp[i] = max activities using first i (sorted by end)  O(n²)
# Both give the same answer; greedy is faster and simpler.
# ----------------------------------------------------------

def activity_selection_greedy(intervals: List[List[int]]) -> int:
    """O(n log n) — sort by end, greedily keep non-overlapping."""
    intervals.sort(key=lambda x: x[1])
    count, last_end = 0, float("-inf")
    for start, end in intervals:
        if start >= last_end:
            count   += 1
            last_end = end
    return count


def activity_selection_dp(intervals: List[List[int]]) -> int:
    """O(n²) DP — equivalent result, slower."""
    intervals.sort(key=lambda x: x[1])
    n  = len(intervals)
    dp = [1] * n
    for i in range(1, n):
        for j in range(i):
            if intervals[j][1] <= intervals[i][0]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


# ----------------------------------------------------------
# Problem 2: 0/1 Knapsack
# ----------------------------------------------------------
# Greedy by value/weight ratio FAILS — counter-example shown.
# DP always gives the correct optimal answer.
# ----------------------------------------------------------

def knapsack_greedy_wrong(weights: List[int], values: List[int],
                          capacity: int) -> int:
    """Sort by value/weight ratio — WRONG for 0/1 knapsack."""
    items  = sorted(zip(weights, values), key=lambda x: x[1] / x[0], reverse=True)
    total  = 0
    used_w = 0
    for w, v in items:
        if used_w + w <= capacity:
            total  += v
            used_w += w
    return total  # not always optimal


def knapsack_dp_correct(weights: List[int], values: List[int],
                        capacity: int) -> int:
    """0/1 knapsack DP — always optimal.  O(n * W)"""
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for cap in range(capacity, w - 1, -1):
            dp[cap] = max(dp[cap], dp[cap - w] + v)
    return dp[capacity]


# ----------------------------------------------------------
# Problem 3: Coin Change
# ----------------------------------------------------------
# Greedy works for canonical coin sets (1,5,10,25…).
# DP is needed for arbitrary denominations.
# ----------------------------------------------------------

def coin_change_greedy(coins: List[int], amount: int) -> int:
    coins.sort(reverse=True)
    count = 0
    for c in coins:
        count  += amount // c
        amount %= c
    return count if amount == 0 else -1


def coin_change_dp(coins: List[int], amount: int) -> int:
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1


# ----------------------------------------------------------
# Decision guide
# ----------------------------------------------------------
def greedy_vs_dp_guide() -> None:
    print("""
=== When to use Greedy vs DP ===

  Use GREEDY when:
    ✓ Problem has a provable "greedy choice property"
    ✓ Each local choice narrows the problem without affecting future choices
    ✓ Examples: activity selection, Huffman, Dijkstra, Prim's, Kruskal's

  Use DP when:
    ✓ Multiple overlapping subproblems
    ✓ Greedy fails on a counter-example
    ✓ Need to explore ALL options and pick the best
    ✓ Examples: 0/1 knapsack, LCS, edit distance, matrix chain

  How to verify greedy is correct:
    1. Try to construct a counter-example.
    2. If none found, prove via exchange argument:
       "Swapping any greedy choice with a non-greedy one cannot improve the answer."
    """)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    greedy_vs_dp_guide()

    # --- Activity Selection ---
    intervals = [[1,3],[2,4],[3,5],[0,6],[5,7],[8,9],[8,10],[2,14]]
    g = activity_selection_greedy([x[:] for x in intervals])
    d = activity_selection_dp([x[:] for x in intervals])
    print(f"Activity selection: greedy={g}, dp={d}  {'✓' if g==d else '✗'}")

    # --- 0/1 Knapsack counter-example ---
    print("\n0/1 Knapsack counter-example:")
    weights = [1, 2, 3]
    values  = [6, 10, 12]
    cap     = 5
    g_ans = knapsack_greedy_wrong(weights, values, cap)
    d_ans = knapsack_dp_correct(weights, values, cap)
    print(f"  weights={weights}, values={values}, capacity={cap}")
    print(f"  greedy={g_ans}, dp={d_ans}")
    print(f"  {'Greedy is WRONG here!' if g_ans != d_ans else 'Same result (coincidence)'}")

    # --- Coin change ---
    print("\nCoin change — canonical set [1,5,10,25], amount=41:")
    canonical = [1, 5, 10, 25]
    cg = coin_change_greedy(canonical[:], 41)
    cd = coin_change_dp(canonical, 41)
    print(f"  greedy={cg}, dp={cd}  {'✓ match' if cg==cd else '✗ differ'}")

    print("\nCoin change — arbitrary [1,3,4], amount=6:")
    arb = [1, 3, 4]
    cg = coin_change_greedy(arb[:], 6)
    cd = coin_change_dp(arb, 6)
    print(f"  greedy={cg}, dp={cd}  {'✓ match' if cg==cd else '✗ Greedy WRONG!'}")
