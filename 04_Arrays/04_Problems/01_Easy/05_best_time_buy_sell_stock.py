"""
Problem: Best Time to Buy and Sell Stock
Number: LeetCode #121 (Part I) / LeetCode #122 (Part II)
Link I:  https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Link II: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/
Difficulty: Easy
Companies: Amazon, Google, Facebook, Microsoft, Apple
Pattern: Greedy / Single Pass

Test Cases:
1. prices=[7,1,5,3,6,4]  -> Part I: 5,  Part II: 7
2. prices=[7,6,4,3,1]    -> Part I: 0,  Part II: 0
3. prices=[1,2,3,4,5]    -> Part I: 4,  Part II: 4
"""

# ============================================================
# BRUTE FORCE — Part I
# Time: O(n²) | Space: O(1)
# Try every buy-sell pair, track maximum profit
# ============================================================
def max_profit_one_brute(prices):
    max_profit = 0
    n = len(prices)
    for i in range(n):
        for j in range(i+1, n):
            max_profit = max(max_profit, prices[j] - prices[i])
    return max_profit

# ============================================================
# OPTIMAL — Part I: Single Pass
# Time: O(n) | Space: O(1)
# Improvement: track minimum price seen so far. At each step,
# profit = current_price - min_price. Update both in one pass.
# ============================================================
def max_profit_one(prices):
    min_price = float('inf')
    max_profit = 0
    for price in prices:
        min_price = min(min_price, price)
        max_profit = max(max_profit, price - min_price)
    return max_profit

# ============================================================
# BRUTE FORCE — Part II
# Time: O(2^n) | Space: O(n) recursion
# Try all combinations of buy/sell days
# ============================================================
def max_profit_multiple_brute(prices):
    def helper(idx, holding):
        if idx == len(prices):
            return 0
        # Option 1: do nothing
        result = helper(idx + 1, holding)
        if holding:
            # Option 2: sell
            result = max(result, prices[idx] + helper(idx + 1, False))
        else:
            # Option 2: buy
            result = max(result, -prices[idx] + helper(idx + 1, True))
        return result
    return helper(0, False)

# ============================================================
# OPTIMAL — Part II: Greedy (Capture Every Upward Slope)
# Time: O(n) | Space: O(1)
# Improvement: add every positive price difference. This is equivalent
# to buying at every local minimum and selling at every local maximum.
# ============================================================
def max_profit_multiple(prices):
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i-1]:
            profit += prices[i] - prices[i-1]
    return profit


print(max_profit_one([7,1,5,3,6,4]),     max_profit_multiple([7,1,5,3,6,4]))  # 5, 7
print(max_profit_one([7,6,4,3,1]),       max_profit_multiple([7,6,4,3,1]))    # 0, 0
print(max_profit_one([1,2,3,4,5]),       max_profit_multiple([1,2,3,4,5]))    # 4, 4
