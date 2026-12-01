"""
Minimum Number of Days to Make m Bouquets
LeetCode 1482: https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/
Difficulty: Medium

Test Cases:
1. bloomDay=[1,10,3,10,2], m=3, k=1  -> 3
2. bloomDay=[1,10,3,10,2], m=3, k=2  -> -1
3. bloomDay=[7,7,7,7,12,7,7], m=2, k=3  -> 12
"""

# ============================================================
# BRUTE FORCE
# Time: O((max_day - min_day) * n) | Space: O(1)
# Try every day from min to max, return first that works
# ============================================================
def min_days_brute(bloomDay, m, k):
    if m * k > len(bloomDay):
        return -1

    def can_make(day):
        bouquets = flowers = 0
        for bloom in bloomDay:
            if bloom <= day:
                flowers += 1
                if flowers == k:
                    bouquets += 1
                    flowers = 0
            else:
                flowers = 0
        return bouquets >= m

    for day in range(min(bloomDay), max(bloomDay) + 1):
        if can_make(day):
            return day
    return -1

# ============================================================
# OPTIMAL — Binary Search on Answer
# Time: O(n log(max_day)) | Space: O(1)
# Improvement: answer space [min_day, max_day] is monotonic —
# if day d works, d+1 also works. Binary search finds the minimum
# valid day in O(log(max_day)) iterations.
# ============================================================
def min_days(bloomDay, m, k):
    if m * k > len(bloomDay):
        return -1

    def can_make(day):
        bouquets = flowers = 0
        for bloom in bloomDay:
            if bloom <= day:
                flowers += 1
                if flowers == k:
                    bouquets += 1
                    flowers = 0
            else:
                flowers = 0
        return bouquets >= m

    left, right = min(bloomDay), max(bloomDay)

    while left < right:
        mid = (left + right) // 2
        if can_make(mid):
            right = mid       # Valid — try earlier
        else:
            left = mid + 1    # Not enough — need more days

    return left


print(min_days([1,10,3,10,2], 3, 1))      # 3
print(min_days([1,10,3,10,2], 3, 2))      # -1
print(min_days([7,7,7,7,12,7,7], 2, 3))  # 12
