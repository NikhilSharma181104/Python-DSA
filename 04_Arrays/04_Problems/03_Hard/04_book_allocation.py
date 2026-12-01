"""
Problem: Allocate Minimum Number of Pages
Number: GFG
Link: https://www.geeksforgeeks.org/allocate-minimum-number-pages/
Difficulty: Hard
Companies: Amazon, Flipkart, Google, Microsoft
Pattern: Binary Search on Answer

Test Cases:
1. arr=[12,34,67,90], m=2  -> 113
2. arr=[10,20,30,40], m=2  -> 60
3. arr=[10,20,30,40], m=4  -> 40
"""

# ============================================================
# BRUTE FORCE
# Time: O(sum * n) | Space: O(1)
# Try every possible max_pages from max(arr) to sum(arr)
# ============================================================
def is_valid(arr, m, max_pages):
    students = 1
    current = 0
    for pages in arr:
        if pages > max_pages: return False
        if current + pages > max_pages:
            students += 1
            current = pages
        else:
            current += pages
    return students <= m

def book_allocation_brute(arr, m):
    if m > len(arr): return -1
    for pages in range(max(arr), sum(arr) + 1):
        if is_valid(arr, m, pages):
            return pages
    return sum(arr)

# ============================================================
# OPTIMAL — Binary Search on Answer
# Time: O(n log(sum)) | Space: O(1)
# Improvement: answer space [max(arr), sum(arr)] is monotonic —
# if max_pages P works, P+1 also works. Binary search finds minimum P
# in O(log S) iterations. Same pattern as Painter's Partition.
# ============================================================
def book_allocation(arr, m):
    if m > len(arr):
        return -1

    left, right = max(arr), sum(arr)
    result = right

    while left <= right:
        mid = (left + right) // 2
        if is_valid(arr, m, mid):
            result = mid
            right = mid - 1
        else:
            left = mid + 1

    return result


print(book_allocation([12,34,67,90], 2))  # 113
print(book_allocation([10,20,30,40], 2))  # 60
print(book_allocation([10,20,30,40], 4))  # 40
