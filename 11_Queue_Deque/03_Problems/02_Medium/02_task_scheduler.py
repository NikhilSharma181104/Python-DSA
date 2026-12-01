"""
Task Scheduler
LeetCode 621 — https://leetcode.com/problems/task-scheduler/

CPU tasks with cooldown n. Same task ke beech mein n idle cycles.
Minimum time find karo to complete all tasks.

Input:  tasks=["A","A","A","B","B","B"], n=2
Output: 8
  A → B → idle → A → B → idle → A → B

Input:  tasks=["A","A","A","B","B","B"], n=0
Output: 6

Approach: Greedy formula
  max_freq = most frequent task ki count
  max_count = kitne tasks hain with max_freq
  result = max(len(tasks), (max_freq-1)*(n+1) + max_count)

Time: O(n), Space: O(1)
"""

from collections import Counter

# ============================================
# SOLUTION: GREEDY FORMULA
# ============================================

def least_interval(tasks, n):
    """
    Key insight:
      - Sabse frequent task ke around schedule karo
      - (max_freq - 1) "slots" of size (n+1) milenge
      - Last slot mein max_freq wale tasks hain

    Example: A=3, B=3, n=2
      [A B _] [A B _] [A B]
       slot1   slot2   last
      (3-1) * (2+1) + 2 = 8

    Time: O(n), Space: O(1)
    """
    freq = Counter(tasks)
    max_freq = max(freq.values())
    max_count = sum(1 for v in freq.values() if v == max_freq)

    return max(len(tasks), (max_freq - 1) * (n + 1) + max_count)

print("--- Task Scheduler ---")
print(least_interval(["A","A","A","B","B","B"], 2))  # 8
print(least_interval(["A","A","A","B","B","B"], 0))  # 6
print(least_interval(["A","A","A","A","A","A","B","C","D","E","F","G"], 2))  # 16
