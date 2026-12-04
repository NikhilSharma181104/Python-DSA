"""
Number of Sub-arrays of Size K and Average >= Threshold
LeetCode 1343: https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/
Difficulty: Medium

Test Cases:
1. arr=[2,2,2,2,5,5,5,8], k=3, threshold=4  -> 3
2. arr=[11,13,17,23,29,31,7,5,2,3], k=3, threshold=5  -> 6
3. arr=[1,1,1,1,1], k=1, threshold=1  -> 5
"""

# ============================================================
# BRUTE FORCE
# Time: O(n*k) | Space: O(1)
# For every starting index, sum k elements and check average
# ============================================================
def num_of_subarrays_brute(arr, k, threshold):
    count = 0
    for i in range(len(arr) - k + 1):
        if sum(arr[i:i+k]) / k >= threshold:   # O(k) sum each time
            count += 1
    return count

# ============================================================
# OPTIMAL — Sliding Window
# Time: O(n) | Space: O(1)
# Improvement: maintain a running window sum, slide it one step at a time.
# Avoids recomputing the full sum for each window.
# ============================================================
def num_of_subarrays(arr, k, threshold):
    window_sum = sum(arr[:k])
    count = 1 if window_sum / k >= threshold else 0

    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]   # Slide window
        if window_sum / k >= threshold:
            count += 1

    return count


print(num_of_subarrays([2,2,2,2,5,5,5,8], 3, 4))               # 3
print(num_of_subarrays([11,13,17,23,29,31,7,5,2,3], 3, 5))     # 6
print(num_of_subarrays([1,1,1,1,1], 1, 1))                      # 5
