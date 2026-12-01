# ============================================================
# Best Time to Buy and Sell Stock  (LeetCode 121 - Easy)
# ============================================================
# prices[i] = price on day i. Buy once, sell once.
# Maximise profit. Return 0 if no profit possible.
#
# Greedy: track minimum price seen so far.
# At each day: profit = price - min_price_so_far.
# Update max_profit and min_price greedily.
#
# prices = [7,1,5,3,6,4]
#   day0: min=7, profit=0
#   day1: min=1, profit=0
#   day2: profit=5-1=4, max=4
#   day3: profit=3-1=2
#   day4: profit=6-1=5, max=5
#   day5: profit=4-1=3
#   Answer: 5
#
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List


def max_profit(prices: List[int]) -> int:
    """
    Single buy+sell transaction.

    >>> max_profit([7,1,5,3,6,4])
    5
    >>> max_profit([7,6,4,3,1])
    0
    >>> max_profit([1,2])
    1
    """
    min_price  = float("inf")
    max_profit_val = 0

    for price in prices:
        min_price      = min(min_price, price)
        max_profit_val = max(max_profit_val, price - min_price)

    return max_profit_val


# ----------------------------------------------------------
# LC 122: Best Time to Buy and Sell Stock II  (Medium)
# ============================================================
# Unlimited transactions (but can only hold one share at a time).
# Greedy: capture every upward price movement.
# Buy at every valley, sell at every peak.
# Equivalent: sum all positive day-to-day differences.
#
# prices = [7,1,5,3,6,4]
#   1→5: +4
#   3→6: +3
#   Total: 7
# ----------------------------------------------------------
def max_profit_ii(prices: List[int]) -> int:
    """
    Unlimited buy+sell transactions.

    >>> max_profit_ii([7,1,5,3,6,4])
    7
    >>> max_profit_ii([1,2,3,4,5])
    4
    >>> max_profit_ii([7,6,4,3,1])
    0
    """
    return sum(max(0, prices[i] - prices[i-1])
               for i in range(1, len(prices)))


if __name__ == "__main__":
    print("=== LC 121 — Buy and Sell Stock I ===")
    cases_121 = [
        ([7,1,5,3,6,4], 5),
        ([7,6,4,3,1],   0),
        ([1,2],         1),
        ([2,4,1],       2),
    ]
    for prices, exp in cases_121:
        r = max_profit(prices[:])
        print(f"  {prices} → {r}  {'✓' if r==exp else '✗'}")

    print("\n=== LC 122 — Buy and Sell Stock II ===")
    cases_122 = [
        ([7,1,5,3,6,4], 7),
        ([1,2,3,4,5],   4),
        ([7,6,4,3,1],   0),
    ]
    for prices, exp in cases_122:
        r = max_profit_ii(prices[:])
        print(f"  {prices} → {r}  {'✓' if r==exp else '✗'}")
