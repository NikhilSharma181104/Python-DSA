"""Merge Sort - Divide and Conquer

Steps:
1. Divide: Split the array in half recursively until single elements remain.
2. Conquer: Each single element is trivially sorted.
3. Merge: Combine two sorted halves by comparing elements one by one.

Advantages:
- Guaranteed O(n log n) time complexity in all cases
- Stable sorting algorithm
- Works well for large datasets
- Good for external sorting (files, databases)

Disadvantages:
- Requires O(n) extra space for merging
- Not in-place sorting
- Slower than quicksort for small arrays due to recursion overhead
"""

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

# Recursive call tree for [38, 27, 43]:
# merge_sort([38, 27, 43])
#   merge_sort([38])
#     → [38]
#   merge_sort([27, 43])
#     merge_sort([27])
#       → [27]
#     merge_sort([43])
#       → [43]
#     merge([27], [43]):
#       27 < 43 → take 27, i=1 (left exhausted)
#       remaining right=[43] → append
#       result = [27, 43]
#
#   merge([38], [27, 43]):
#     i=0, j=0: 38 > 27 → take 27, j=1
#     i=0, j=1: 38 < 43 → take 38, i=1 (left exhausted)
#     remaining right=[43] → append
#     result = [27, 38, 43]

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    # left=[38], right=[27,43]  (example from above)

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result
    # Returns merged sorted array


print("Merge Sort:", merge_sort([38, 27, 43, 3, 9, 82, 10]))
# Time: O(n log n), Space: O(n), Stable: Yes
# Use when: Large arrays, stability required, guaranteed O(n log n) needed
