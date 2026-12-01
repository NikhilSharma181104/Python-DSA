"""
Problem: Painter's Partition Problem
Number: GFG
Link: https://www.geeksforgeeks.org/painters-partition-problem/
Difficulty: Hard
Companies: Amazon, Flipkart, Google, Microsoft
Pattern: Binary Search on Answer

n boards with lengths arr[]. k painters, each paints only consecutive boards.
Minimize the maximum time taken.

Test Cases:
1. arr=[10,20,30,40], k=2  -> 60
2. arr=[10,20,30,40], k=3  -> 40
3. arr=[5,5,5,5],     k=2  -> 10
"""

# ============================================================
# BRUTE FORCE
# Time: O(sum * n) | Space: O(1)
# Try every possible answer from max(arr) to sum(arr)
# ============================================================
def can_paint(arr, k, max_time):
    painters = 1
    current = 0
    for board in arr:
        if board > max_time: return False
        if current + board > max_time:
            painters += 1
            current = board
        else:
            current += board
    return painters <= k

def painters_partition_brute(arr, k):
    for time in range(max(arr), sum(arr) + 1):
        if can_paint(arr, k, time):
            return time
    return sum(arr)

# ============================================================
# OPTIMAL — Binary Search on Answer
# Time: O(n log(sum)) | Space: O(1)
# Improvement: answer space [max(arr), sum(arr)] is monotonic —
# if time T works, T+1 also works. Binary search finds minimum T
# in O(log S) iterations instead of linear scan over all values.
# ============================================================
def painters_partition(arr, k):
    left, right = max(arr), sum(arr)
    result = right

    while left <= right:
        mid = (left + right) // 2
        if can_paint(arr, k, mid):
            result = mid
            right = mid - 1
        else:
            left = mid + 1

    return result


print(painters_partition([10,20,30,40], 2))  # 60
print(painters_partition([10,20,30,40], 3))  # 40
print(painters_partition([5,5,5,5], 2))      # 10
