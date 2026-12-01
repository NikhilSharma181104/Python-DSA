"""
Daily Temperatures
LeetCode 739 — https://leetcode.com/problems/daily-temperatures/

Har din ke liye, kitne din baad temperature warm hoga?

Input:  [73, 74, 75, 71, 69, 72, 76, 73]
Output: [1, 1, 4, 2, 1, 1, 0, 0]
  Day 0 (73°) → 1 day baad (74° on day 1)
  Day 1 (74°) → 1 day baad (75° on day 2)
  Day 2 (75°) → 4 days baad (76° on day 6)
  ...

Approach: Monotonic Decreasing Stack (store indices)

Time: O(n)
Space: O(n)
"""

# ============================================
# BRUTE FORCE
# Time: O(n²), Space: O(1)
# ============================================

def daily_temperatures_brute(temperatures):
    n = len(temperatures)
    result = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if temperatures[j] > temperatures[i]:
                result[i] = j - i
                break
    return result


# ============================================
# OPTIMAL: MONOTONIC STACK
# Time: O(n), Space: O(n)
# ============================================

def daily_temperatures(temperatures):
    """
    Monotonic Decreasing Stack (stores indices):
    - Stack mein un dino ke indices rakho jinhe warmer day nahi mila
    - Jab warmer day mile → pop karke difference calculate karo

    Time: O(n) — har element max ek baar push, ek baar pop
    Space: O(n)
    """
    n = len(temperatures)
    result = [0] * n
    stack = []   # indices of days waiting for warmer weather

    for i in range(n):
        # Current day warmer hai stack top se?
        while stack and temperatures[stack[-1]] < temperatures[i]:
            prev_day = stack.pop()
            result[prev_day] = i - prev_day   # days to wait
        stack.append(i)

    # Stack mein bache indices → no warmer day → result stays 0
    return result


# ============================================
# TRACE
# ============================================

print("--- Trace: [73,74,75,71,69,72,76,73] ---")
temps = [73, 74, 75, 71, 69, 72, 76, 73]
n = len(temps)
result = [0] * n
stack = []

for i in range(n):
    print(f"  day {i} ({temps[i]}°): stack={[f'd{j}({temps[j]})' for j in stack]}", end="")
    while stack and temps[stack[-1]] < temps[i]:
        prev = stack.pop()
        result[prev] = i - prev
        print(f" → wait[{prev}]={result[prev]}", end="")
    stack.append(i)
    print()
print(f"  Result: {result}")


# ============================================
# TESTS
# ============================================

print("\n--- Daily Temperatures ---")
print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))  # [1,1,4,2,1,1,0,0]
print(daily_temperatures([30, 40, 50, 60]))                  # [1,1,1,0]
print(daily_temperatures([30, 60, 90]))                      # [1,1,0]

print("\n--- Brute Force Verify ---")
print(daily_temperatures_brute([73, 74, 75, 71, 69, 72, 76, 73]))
