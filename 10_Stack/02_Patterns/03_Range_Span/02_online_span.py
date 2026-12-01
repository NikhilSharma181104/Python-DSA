"""
Online Stock Span
LeetCode 901 — https://leetcode.com/problems/online-stock-span/

Class-based version — prices ek ek karke aate hain (streaming).

Design a class with:
  next(price) → return span for today's price

Input:  next calls: 100, 80, 60, 70, 60, 85, 100
Output:              1,   1,  1,  2,  1,  4,   6

Approach: Same monotonic stack but maintained as instance variable.

Time: O(1) amortized per call, Space: O(n)
"""

class StockSpanner:
    """
    Stack mein (price, span) pairs store karo.
    Jab current price >= top price → top ka span bhi current mein add karo.

    Why store span?
      Agar price[i] ne price[j] ko pop kiya,
      to price[j] ke pehle aane wale days (span[j]) bhi
      current price ke span mein count hote hain.
      → span[i] += span[j] (skip over already computed spans)

    Time: O(1) amortized, Space: O(n)
    """

    def __init__(self):
        self.stack = []   # (price, span) pairs

    def next(self, price: int) -> int:
        span = 1

        # Jab top price <= current price → pop aur span add karo
        while self.stack and self.stack[-1][0] <= price:
            _, top_span = self.stack.pop()
            span += top_span

        self.stack.append((price, span))
        return span


# ============================================
# TRACE
# ============================================

print("--- Online Stock Span Trace ---")
s = StockSpanner()
prices = [100, 80, 60, 70, 60, 85, 100]
for p in prices:
    span = s.next(p)
    print(f"  next({p:3}) → span={span}, stack={s.stack}")


# ============================================
# TESTS
# ============================================

print("\n--- Online Stock Span ---")
s2 = StockSpanner()
inputs = [100, 80, 60, 70, 60, 85, 100]
results = [s2.next(p) for p in inputs]
print("Prices:", inputs)
print("Spans: ", results)   # [1,1,1,2,1,4,6]

print()
s3 = StockSpanner()
inputs2 = [10, 4, 5, 90, 120, 80]
results2 = [s3.next(p) for p in inputs2]
print("Prices:", inputs2)
print("Spans: ", results2)  # [1,1,2,4,5,1]
