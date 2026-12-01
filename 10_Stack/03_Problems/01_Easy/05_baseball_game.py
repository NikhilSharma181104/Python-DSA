"""
Baseball Game
LeetCode 682 — https://leetcode.com/problems/baseball-game/

Operations:
  Integer → add that score
  "+" → sum of previous two scores
  "D" → double of previous score
  "C" → cancel/remove previous score

Input:  ["5","2","C","D","+"]
Output: 30
  5       → [5]
  2       → [5, 2]
  C       → [5]         (cancel 2)
  D       → [5, 10]     (double of 5)
  +       → [5, 10, 15] (5+10=15)
  Sum = 5+10+15 = 30

Time: O(n), Space: O(n)
"""

def cal_points(operations):
    stack = []
    for op in operations:
        if op == '+':
            stack.append(stack[-1] + stack[-2])
        elif op == 'D':
            stack.append(stack[-1] * 2)
        elif op == 'C':
            stack.pop()
        else:
            stack.append(int(op))
    return sum(stack)

print("--- Baseball Game ---")
print(cal_points(["5","2","C","D","+"]))       # 30
print(cal_points(["5","-2","4","C","D","9","+","+"]))  # 27
print(cal_points(["1","C"]))                   # 0
