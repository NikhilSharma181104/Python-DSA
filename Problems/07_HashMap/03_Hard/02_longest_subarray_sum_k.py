"""
Longest Subarray with Sum K
(Negative numbers allowed)

Problem:
Sum = k wala sabse lamba subarray dhundo.

Input: nums = [1, -1, 5, -2, 3], k = 3
Output: 4 → subarray [1, -1, 5, -2]

Input: nums = [-2, -1, 2, 1], k = 1
Output: 2 → subarray [-1, 2]
"""

# ============================================
# APPROACH: Prefix Sum + HashMap (first seen index)
# Time: O(n), Space: O(n)
# ============================================

"""
Key Insight:
prefix_sum[i] - prefix_sum[j] = k
→ prefix_sum[j] = prefix_sum[i] - k

Agar prefix_sum[i] - k pehle dekha hai at index j,
to subarray j+1 to i ka sum = k, length = i - j

Longest ke liye: pehli baar dekha index store karo (not latest)

nums = [1, -1, 5, -2, 3], k = 3

prefix_sum = 0 → first_seen = {0: -1}  ← index -1 (before array)

i=0: ps=1, need=1-3=-2 → not in first_seen → first_seen={0:-1, 1:0}
i=1: ps=0, need=0-3=-3 → not in first_seen → 0 already in first_seen (don't update!)
i=2: ps=5, need=5-3=2 → not in first_seen → first_seen[5]=2
i=3: ps=3, need=3-3=0 → 0 in first_seen at -1! → length = 3-(-1) = 4 ✓
i=4: ps=6, need=6-3=3 → not in first_seen → first_seen[6]=4

Max length = 4
"""

def longest_subarray_sum_k(nums, k):
    first_seen = {0: -1}   # {prefix_sum: first_index}
    prefix_sum = 0
    max_len = 0

    for i, num in enumerate(nums):
        prefix_sum += num

        need = prefix_sum - k
        if need in first_seen:
            max_len = max(max_len, i - first_seen[need])

        # Sirf pehli baar store karo (longest subarray ke liye)
        if prefix_sum not in first_seen:
            first_seen[prefix_sum] = i

    return max_len

# ============================================
# TEST
# ============================================

print("--- Longest Subarray with Sum K ---")
tests = [
    ([1, -1, 5, -2, 3], 3, 4),
    ([-2, -1, 2, 1], 1, 2),
    ([1, 2, 3], 3, 2),
    ([1, 1, 1], 2, 2),
    ([0, 0, 0, 0, 0], 0, 5),
]

for nums, k, expected in tests:
    result = longest_subarray_sum_k(nums, k)
    status = "✓" if result == expected else "✗"
    print(f"{status} nums={nums}, k={k} → {result} (expected:{expected})")
