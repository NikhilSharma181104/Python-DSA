"""
Stock Span Problem
LeetCode 901 (Online Stock Span)

Classic definition: Har din ke liye, kitne consecutive days pehle
price current day ke price se LESS THAN OR EQUAL TO tha.

Input:  [100, 80, 60, 70, 60, 85, 100]
Output: [  1,  1,  1,  2,  1,  4,   6]

  Day 0 (100): No previous day → span = 1
  Day 1 ( 80): price[0]=100 > 80 → stop → span = 1
  Day 2 ( 60): price[1]=80  > 60 → stop → span = 1
  Day 3 ( 70): price[2]=60 ≤ 70 → count, price[1]=80 > 70 → stop → span = 2
  Day 4 ( 60): price[3]=70 > 60 → stop → span = 1
  Day 5 ( 85): price[4]=60 ≤ 85, price[3]=70 ≤ 85, price[2]=60 ≤ 85,
               price[1]=80 ≤ 85, price[0]=100 > 85 → stop → span = 4
  Day 6 (100): all 6 previous ≤ 100 → span = 6

Approach: Monotonic Decreasing Stack (stores indices)
Time: O(n), Space: O(n)
"""

# ============================================
# BRUTE FORCE
# Time: O(n²), Space: O(1)
# ============================================

def stock_span_brute(prices):
    n = len(prices)
    span = [1] * n
    for i in range(n):
        j = i - 1
        while j >= 0 and prices[j] <= prices[i]:
            span[i] += 1
            j -= 1
    return span


# ============================================
# OPTIMAL: MONOTONIC DECREASING STACK
# Time: O(n), Space: O(n)
# ============================================

def stock_span(prices):
    """
    Monotonic Decreasing Stack (stores indices):
    - Jab current price >= stack top price → pop (woh days span mein counted)
    - Stack top = last day with price GREATER than current
    - span[i] = i - stack[-1]   (agar stack nonempty)
              = i + 1            (agar stack empty — sabse bada price)

    Time: O(n) — har element max ek push + ek pop
    Space: O(n)
    """
    n = len(prices)
    span = [1] * n
    stack = []   # indices, decreasing by prices[index]

    for i in range(n):
        # Pop jab tak stack top price <= current price
        while stack and prices[stack[-1]] <= prices[i]:
            stack.pop()

        # Span = distance to last greater price (ya start of array)
        span[i] = i - stack[-1] if stack else i + 1
        stack.append(i)

    return span


# ============================================
# TRACE
# ============================================

print("--- Trace: [100,80,60,70,60,85,100] ---")
prices = [100, 80, 60, 70, 60, 85, 100]
n = len(prices)
span = [1] * n
stack = []

for i in range(n):
    print(f"  day {i} (price={prices[i]}): stack={[prices[j] for j in stack]}", end="")
    while stack and prices[stack[-1]] <= prices[i]:
        popped = stack.pop()
        print(f" → pop {prices[popped]}", end="")
    span[i] = i - stack[-1] if stack else i + 1
    stack.append(i)
    print(f" → span[{i}]={span[i]}")
print(f"  Span: {span}")


# ============================================
# TESTS
# ============================================

print("\n--- Stock Span ---")
print(stock_span([100, 80, 60, 70, 60, 85, 100]))  # [1,1,1,2,1,4,6]
print(stock_span([10, 4, 5, 90, 120, 80]))          # [1,1,2,4,5,1]
print(stock_span([1, 2, 3, 4, 5]))                  # [1,2,3,4,5]

print("\n--- Brute Force Verify ---")
print(stock_span_brute([100, 80, 60, 70, 60, 85, 100]))
