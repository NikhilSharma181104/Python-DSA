# ============================================================
# Unbounded Knapsack — Each item can be used unlimited times
# ============================================================
# Inner loop FORWARDS — allows reusing the same item.
# ============================================================

from typing import List


# ----------------------------------------------------------
# Classic Unbounded Knapsack
# ----------------------------------------------------------
def unbounded_knapsack(weights: List[int], values: List[int], capacity: int) -> int:
    dp = [0] * (capacity + 1)
    for cap in range(1, capacity + 1):
        for w, v in zip(weights, values):
            if w <= cap:
                dp[cap] = max(dp[cap], dp[cap - w] + v)
    return dp[capacity]


# ----------------------------------------------------------
# LeetCode 322: Coin Change  (Medium)
# ----------------------------------------------------------
# Minimum coins to make amount. Coins reusable.
# dp[a] = min coins to make amount a
# dp[a] = min(dp[a - coin] + 1) for each coin <= a
# ----------------------------------------------------------
def coin_change(coins: List[int], amount: int) -> int:
    dp    = [float("inf")] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1


# ----------------------------------------------------------
# LeetCode 518: Coin Change II  (Medium)
# ----------------------------------------------------------
# Count number of combinations that make up the amount.
# dp[a] = number of ways to make amount a
#
# KEY: outer loop = coins, inner = amounts (FORWARDS)
# This ensures each combination counted once (not permutations).
# If we looped amounts outer, we'd count [1,2] and [2,1] separately.
# ----------------------------------------------------------
def change(amount: int, coins: List[int]) -> int:
    dp    = [0] * (amount + 1)
    dp[0] = 1   # one way to make 0: use nothing
    for coin in coins:
        for a in range(coin, amount + 1):
            dp[a] += dp[a - coin]
    return dp[amount]


# ----------------------------------------------------------
# Rod Cutting Problem
# ----------------------------------------------------------
# Rod of length n, prices[i] = price of length i+1.
# Cut rod to maximise total price.
# = Unbounded knapsack: items are rod pieces (length=weight, price=value)
# ----------------------------------------------------------
def rod_cutting(prices: List[int], n: int) -> int:
    dp = [0] * (n + 1)
    for length in range(1, n + 1):
        for cut in range(1, length + 1):
            dp[length] = max(dp[length], prices[cut - 1] + dp[length - cut])
    return dp[n]


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Unbounded Knapsack ===")
    r = unbounded_knapsack([2,3,4,5],[3,4,5,6], 8)
    print(f"  max value: {r}  {'✓' if r==10 else '✗'}")

    print("\n=== Coin Change ===")
    for coins, amt, exp in [([1,5,11],15,3),([2],3,-1),([1,2,5],11,3)]:
        r = coin_change(coins, amt)
        print(f"  coins={coins}, amount={amt}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Coin Change II ===")
    for amt, coins, exp in [(5,[1,2,5],4),(3,[2],0),(10,[10],1)]:
        r = change(amt, coins)
        print(f"  amount={amt}, coins={coins}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Rod Cutting ===")
    prices = [1,5,8,9,10,17,17,20]   # price[i] = price of length i+1
    for n, exp in [(4,10),(8,22)]:
        r = rod_cutting(prices, n)
        print(f"  n={n}: {r}  {'✓' if r==exp else '✗'}")
