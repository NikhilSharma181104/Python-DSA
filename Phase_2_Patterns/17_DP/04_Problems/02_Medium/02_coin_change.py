# ============================================================
# Coin Change  (LeetCode 322 - Medium)
# ============================================================
# Minimum coins to make amount. Unlimited use of each coin.
# dp[a] = min(dp[a-coin]+1) for all coins
# Time: O(amount * n)  Space: O(amount)
# ============================================================

from typing import List

def coin_change(coins: List[int], amount: int) -> int:
    dp    = [float("inf")] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1

if __name__ == "__main__":
    for coins, amt, exp in [([1,5,11],15,3),([2],3,-1),([1,2,5],11,3)]:
        r = coin_change(coins, amt)
        print(f"  coins={coins}, amount={amt}: {r}  {'✓' if r==exp else '✗'}")
