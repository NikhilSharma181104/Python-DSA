"""
Problem: Jump Game I & II
Number: LeetCode #55 (Part I) / LeetCode #45 (Part II)
Link I:  https://leetcode.com/problems/jump-game/
Link II: https://leetcode.com/problems/jump-game-ii/
Difficulty: Medium
Companies: Amazon, Google, Microsoft, Facebook
Pattern: Greedy

Test Cases:
1. [2,3,1,1,4]  -> Part I: True,  Part II: 2
2. [3,2,1,0,4]  -> Part I: False
3. [2,3,0,1,4]  -> Part I: True,  Part II: 2
"""

# ============================================================
# BRUTE FORCE — Part I
# Time: O(2^n) | Space: O(n) recursion
# Try all possible jump sequences recursively
# ============================================================
def can_jump_brute(arr):
    def helper(idx):
        if idx >= len(arr) - 1:
            return True
        for jump in range(1, arr[idx] + 1):
            if helper(idx + jump):
                return True
        return False
    return helper(0)

# ============================================================
# BETTER — DP
# Time: O(n²) | Space: O(n)
# Improvement: mark each index reachable or not. Propagate forward.
# ============================================================
def can_jump_dp(arr):
    n = len(arr)
    reachable = [False] * n
    reachable[0] = True
    for i in range(n):
        if reachable[i]:
            for j in range(i+1, min(i + arr[i] + 1, n)):
                reachable[j] = True
    return reachable[n-1]

# ============================================================
# OPTIMAL — Part I: Greedy
# Time: O(n) | Space: O(1)
# Improvement: track max reachable index. If current index exceeds it, stuck.
# ============================================================
def can_jump(arr):
    max_reach = 0
    for i in range(len(arr)):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + arr[i])
    return True

# ============================================================
# BRUTE FORCE — Part II
# Time: O(n²) | Space: O(n)
# BFS level by level — each level = one jump
# ============================================================
def min_jumps_bfs(arr):
    from collections import deque
    n = len(arr)
    if n <= 1: return 0
    visited = [False] * n
    queue = deque([(0, 0)])
    visited[0] = True
    while queue:
        idx, jumps = queue.popleft()
        for step in range(1, arr[idx] + 1):
            nxt = idx + step
            if nxt >= n - 1: return jumps + 1
            if not visited[nxt]:
                visited[nxt] = True
                queue.append((nxt, jumps + 1))
    return -1

# ============================================================
# OPTIMAL — Part II: Greedy BFS
# Time: O(n) | Space: O(1)
# Improvement: at each jump boundary, extend to farthest reachable point.
# No queue needed — just track current boundary and farthest.
# ============================================================
def min_jumps(arr):
    n = len(arr)
    if n <= 1: return 0
    jumps = current_end = farthest = 0
    for i in range(n - 1):
        farthest = max(farthest, i + arr[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
            if current_end >= n - 1:
                break
    return jumps


print(can_jump([2,3,1,1,4]), min_jumps([2,3,1,1,4]))  # True, 2
print(can_jump([3,2,1,0,4]))                            # False
print(can_jump([2,3,0,1,4]), min_jumps([2,3,0,1,4]))  # True, 2
