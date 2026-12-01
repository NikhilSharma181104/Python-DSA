"""
Daily Temperatures
LeetCode 739 — https://leetcode.com/problems/daily-temperatures/

Input:  [73,74,75,71,69,72,76,73]
Output: [1,1,4,2,1,1,0,0]
"""

def daily_temperatures(temperatures):
    n = len(temperatures)
    result = [0] * n
    stack = []   # indices, monotonic decreasing by temperature

    for i in range(n):
        while stack and temperatures[stack[-1]] < temperatures[i]:
            prev = stack.pop()
            result[prev] = i - prev
        stack.append(i)

    return result

print("--- Daily Temperatures ---")
print(daily_temperatures([73,74,75,71,69,72,76,73]))  # [1,1,4,2,1,1,0,0]
print(daily_temperatures([30,40,50,60]))              # [1,1,1,0]
print(daily_temperatures([30,60,90]))                 # [1,1,0]
