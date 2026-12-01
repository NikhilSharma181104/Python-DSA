"""
4Sum II
LeetCode 454 — https://leetcode.com/problems/4sum-ii/

Problem:
4 arrays A, B, C, D mein se ek-ek element lo.
Kitne tuples (i,j,k,l) hain jahan A[i]+B[j]+C[k]+D[l] = 0?

Input: A=[1,2], B=[-2,-1], C=[-1,2], D=[0,2]
Output: 2
Explanation:
  (0,0,0,1): A[0]+B[0]+C[0]+D[1] = 1+(-2)+(-1)+2 = 0
  (1,1,0,0): A[1]+B[1]+C[0]+D[0] = 2+(-1)+(-1)+0 = 0
"""

# ============================================
# APPROACH: Split into two halves + HashMap
# Time: O(n²), Space: O(n²)
# ============================================

"""
Idea:
- Brute force: O(n^4) — 4 nested loops
- Better: A+B ke saare sums store karo HashMap mein
          C+D ke saare sums ke liye complement = -(c+d) dhundo

Step 1: A aur B ke saare pairs ka sum → HashMap mein store karo
        ab_sums = {sum: count}

Step 2: C aur D ke saare pairs ke liye:
        complement = -(c + d)
        agar complement in ab_sums → count += ab_sums[complement]

A=[1,2], B=[-2,-1]
ab_sums:
  1+(-2) = -1 → {-1: 1}
  1+(-1) = 0  → {-1:1, 0:1}
  2+(-2) = 0  → {-1:1, 0:2}
  2+(-1) = 1  → {-1:1, 0:2, 1:1}

C=[-1,2], D=[0,2]
  c=-1, d=0: complement = -(-1+0) = 1 → ab_sums[1]=1 → count=1
  c=-1, d=2: complement = -(-1+2) = -1 → ab_sums[-1]=1 → count=2
  c=2,  d=0: complement = -(2+0) = -2 → not in ab_sums
  c=2,  d=2: complement = -(2+2) = -4 → not in ab_sums

Answer: 2 ✓
"""

from collections import defaultdict

def four_sum_count(A, B, C, D):
    ab_sums = defaultdict(int)

    # Step 1: A+B ke saare sums store karo
    for a in A:
        for b in B:
            ab_sums[a + b] += 1

    # Step 2: C+D ke liye complement dhundo
    count = 0
    for c in C:
        for d in D:
            complement = -(c + d)
            count += ab_sums[complement]

    return count

# ============================================
# TEST
# ============================================

print("--- 4Sum II ---")
A = [1, 2]
B = [-2, -1]
C = [-1, 2]
D = [0, 2]
print(f"A={A}, B={B}, C={C}, D={D}")
print(f"Count: {four_sum_count(A, B, C, D)}")  # 2

A2 = [0]
B2 = [0]
C2 = [0]
D2 = [0]
print(f"\nA={A2}, B={B2}, C={C2}, D={D2}")
print(f"Count: {four_sum_count(A2, B2, C2, D2)}")  # 1
