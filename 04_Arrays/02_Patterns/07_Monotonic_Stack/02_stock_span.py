"""
Problem: Online Stock Span
Number: LeetCode #901
Link: https://leetcode.com/problems/online-stock-span/
Difficulty: Medium
Companies: Amazon, Google, Microsoft, Goldman Sachs
Pattern: Monotonic Stack

For each day's price, find the span = number of consecutive days (including today)
where price was <= today's price.

Test Cases:
prices = [100, 80, 60, 70, 60, 75, 85]
spans  = [1,   1,  1,  2,  1,  4,  6]

Explanation for 75: days [60,70,60,75] all <= 75 → span = 4
"""

def calculate_span(prices):
    """
    Monotonic decreasing stack stores (price, span) pairs.
    When current price >= stack top price, absorb its span (merge spans).
    Time:  O(n)  — each price pushed and popped at most once
    Space: O(n)  — stack holds at most n (price, span) pairs
    """
    stack = []   # (price, span)
    result = []

    for price in prices:
        span = 1
        while stack and stack[-1][0] <= price:
            span += stack.pop()[1]   # Absorb span of smaller/equal days
        stack.append((price, span))
        result.append(span)

    return result


def calculate_span_index(prices):
    """
    Index-based variant: stack stores indices of days with greater prices.
    Span = current index - index of last greater price.
    Time:  O(n)  — each index pushed and popped at most once
    Space: O(n)  — stack holds at most n indices
    """
    n = len(prices)
    stack = []   # indices of days with strictly greater prices
    result = []

    for i in range(n):
        while stack and prices[stack[-1]] <= prices[i]:
            stack.pop()
        span = i - stack[-1] if stack else i + 1
        stack.append(i)
        result.append(span)

    return result


prices = [100, 80, 60, 70, 60, 75, 85]
print(calculate_span(prices))        # [1, 1, 1, 2, 1, 4, 6]
print(calculate_span_index(prices))  # [1, 1, 1, 2, 1, 4, 6]
