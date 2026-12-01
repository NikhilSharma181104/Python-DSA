# ============================================================
# What is a Greedy Algorithm? — Coin Change (Standard Coins)
# ============================================================
# Given an amount, find the minimum number of coins using
# standard denominations.
#
# Greedy works here because the denominations are "canonical"
# (each denomination covers the gap left by the smaller ones).
#
# WARNING: Greedy FAILS for arbitrary denominations.
# coins=[1,3,4], amount=6
#   Greedy: 4+1+1 = 3 coins
#   Optimal: 3+3  = 2 coins   ← DP needed
#
# Time: O(n log n) for sort + O(amount/min_coin) iterations
# Space: O(1) auxiliary
# ============================================================

from typing import List, Tuple


def min_coins(coins: List[int], amount: int) -> Tuple[int, List[int]]:
    """
    Return (count, coin_list) for the minimum number of coins
    needed to make `amount` using standard denominations.
    Returns (-1, []) if exact change is impossible.
    """
    coins.sort(reverse=True)   # largest coins first

    count  = 0
    result: List[int] = []

    for coin in coins:
        if amount == 0:
            break
        num_coins = amount // coin
        if num_coins > 0:
            count  += num_coins
            amount -= num_coins * coin
            result.extend([coin] * num_coins)

    if amount != 0:
        return -1, []   # cannot make exact change

    return count, result


# ----------------------------------------------------------
# Greedy FAILS example — use DP for arbitrary denominations
# ----------------------------------------------------------
def min_coins_dp(coins: List[int], amount: int) -> int:
    """
    DP approach — always correct regardless of denomination set.
    Time: O(n * amount)  Space: O(amount)
    """
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1


# ----------------------------------------------------------
# Greedy choice property demo
# ----------------------------------------------------------
def greedy_choice_demo():
    print("=== Greedy Choice Property ===")
    print("Coins [1,3,4], amount=6:")
    print(f"  Greedy: {min_coins([1, 3, 4], 6)}")     # may give 3
    print(f"  DP:     {min_coins_dp([1, 3, 4], 6)}")  # gives 2 (optimal)
    print("  → Greedy fails; DP needed for arbitrary denominations.\n")

    print("Coins [1,2,5,10,20,50,100,500,1000], amount=93:")
    coins  = [1, 2, 5, 10, 20, 50, 100, 500, 1000]
    count, used = min_coins(coins[:], 93)
    print(f"  Greedy: {count} coins → {used}")
    dp_ans = min_coins_dp(coins, 93)
    print(f"  DP:     {dp_ans} coins")
    print(f"  Match: {'✓' if count == dp_ans else '✗'}\n")


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    greedy_choice_demo()

    # Additional test cases
    cases = [
        ([1, 5, 10, 25], 41),   # US coins: 25+10+5+1 = 4 coins
        ([1, 5, 10, 25], 30),   # 25+5 = 2 coins
        ([2], 3),               # impossible
    ]
    print("=== Additional Tests ===")
    for coins, amount in cases:
        count, used = min_coins(coins[:], amount)
        dp_ans      = min_coins_dp(coins, amount)
        match       = "✓" if count == dp_ans else "✗"
        print(f"  coins={coins}, amount={amount}: greedy={count} dp={dp_ans} {match}")
        if count != -1:
            print(f"    → {used}")
