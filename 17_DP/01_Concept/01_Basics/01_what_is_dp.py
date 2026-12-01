# ============================================================
# What is Dynamic Programming?
# ============================================================
# Demonstrates the difference between naive recursion,
# memoisation, and tabulation on Fibonacci and Coin Change.
# ============================================================

import sys
sys.setrecursionlimit(10000)


# ----------------------------------------------------------
# Fibonacci — three versions
# ----------------------------------------------------------
def fib_naive(n: int) -> int:
    """Brute force: O(2^n) — recomputes same subproblems."""
    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


def fib_memo(n: int, memo: dict = None) -> int:
    """Top-down DP: O(n) time, O(n) space."""
    if memo is None:
        memo = {}
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


def fib_tab(n: int) -> int:
    """Bottom-up DP: O(n) time, O(n) space."""
    if n <= 1:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


def fib_optimised(n: int) -> int:
    """Space-optimised: O(n) time, O(1) space."""
    if n <= 1:
        return n
    prev2, prev1 = 0, 1
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev2 + prev1
    return prev1


# ----------------------------------------------------------
# Coin Change — classic DP problem
# Minimum coins to make amount
# ----------------------------------------------------------
from typing import List


def coin_change_naive(coins: List[int], amount: int) -> int:
    """Brute force: exponential. For small amounts only."""
    if amount == 0:
        return 0
    min_coins = float("inf")
    for coin in coins:
        if coin <= amount:
            result = coin_change_naive(coins, amount - coin)
            if result != float("inf"):
                min_coins = min(min_coins, result + 1)
    return min_coins


def coin_change_memo(coins: List[int], amount: int) -> int:
    """Top-down DP with memoisation: O(amount * n)."""
    memo = {}

    def dp(rem: int) -> int:
        if rem == 0:  return 0
        if rem < 0:   return float("inf")
        if rem in memo: return memo[rem]
        memo[rem] = min(dp(rem - c) + 1 for c in coins)
        return memo[rem]

    result = dp(amount)
    return result if result != float("inf") else -1


def coin_change_tab(coins: List[int], amount: int) -> int:
    """Bottom-up DP: O(amount * n) time, O(amount) space."""
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Fibonacci ===")
    for n in [0, 1, 5, 10, 30]:
        print(f"  fib({n:2d}): naive={fib_naive(n)}, "
              f"memo={fib_memo(n)}, tab={fib_tab(n)}, opt={fib_optimised(n)}")

    print("\n=== Coin Change ===")
    cases = [([1,5,11], 15), ([2], 3), ([1,2,5], 11)]
    for coins, amt in cases:
        m = coin_change_memo(coins[:], amt)
        t = coin_change_tab(coins[:], amt)
        print(f"  coins={coins}, amount={amt}: memo={m}, tab={t}")
