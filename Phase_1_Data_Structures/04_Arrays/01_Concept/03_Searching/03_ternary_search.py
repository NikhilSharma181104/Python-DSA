"""
Ternary Search

Divides the search space into 3 parts using 2 midpoints.
Works on two types of arrays:

1. MONOTONIC array  — find a specific target (like binary search, but 3 parts)
2. UNIMODAL array   — find peak (max) or valley (min)

Key Difference from Binary Search:
- Binary Search: 2 parts, 1 comparison per step  → O(log2 n)
- Ternary Search: 3 parts, 2 comparisons per step → O(log3 n)

log3(n) < log2(n) in steps, but 2 comparisons per step makes binary search
practically faster for sorted arrays. Ternary search shines on unimodal arrays
where binary search cannot be applied.

Time: O(log3 n) iterative | O(log3 n) recursive (with O(log n) stack space)
Space: O(1) iterative     | O(log n) recursive
"""

# ============================================
# PART 1: MONOTONIC ARRAY — Find Target
# ============================================

"""
Monotonic = strictly increasing or strictly decreasing.

    Increasing: [1, 3, 5, 7, 9, 11]
    Decreasing: [11, 9, 7, 5, 3, 1]

Divide into 3 parts using mid1 and mid2:
    mid1 = left + (right - left) // 3
    mid2 = right - (right - left) // 3

    if target == arr[mid1] or arr[mid2]: found
    if target < arr[mid1]: search left third
    if target > arr[mid2]: search right third
    else: search middle third
"""

def ternary_search_monotonic(arr, target):
    """
    Find target in a sorted (monotonic increasing) array.
    Time:  O(log3 n)  — eliminates 1/3 of search space each step
    Space: O(1)       — iterative, no extra space
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid1 = left + (right - left) // 3
        mid2 = right - (right - left) // 3

        if arr[mid1] == target:
            return mid1
        if arr[mid2] == target:
            return mid2

        if target < arr[mid1]:
            right = mid1 - 1        # Target in left third
        elif target > arr[mid2]:
            left = mid2 + 1         # Target in right third
        else:
            left = mid1 + 1         # Target in middle third
            right = mid2 - 1

    return -1   # Not found


def ternary_search_monotonic_decreasing(arr, target):
    """
    Find target in a monotonic decreasing array.
    Time:  O(log3 n) | Space: O(1)
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid1 = left + (right - left) // 3
        mid2 = right - (right - left) // 3

        if arr[mid1] == target:
            return mid1
        if arr[mid2] == target:
            return mid2

        if target > arr[mid1]:
            right = mid1 - 1        # Target in left third (larger values)
        elif target < arr[mid2]:
            left = mid2 + 1         # Target in right third (smaller values)
        else:
            left = mid1 + 1
            right = mid2 - 1

    return -1


# --- Examples ---
arr_inc = [1, 3, 5, 7, 9, 11, 13, 15]
print("=== Monotonic Increasing ===")
print(f"Array: {arr_inc}")
print(f"Search 7  -> index {ternary_search_monotonic(arr_inc, 7)}")   # 3
print(f"Search 1  -> index {ternary_search_monotonic(arr_inc, 1)}")   # 0
print(f"Search 15 -> index {ternary_search_monotonic(arr_inc, 15)}")  # 7
print(f"Search 6  -> index {ternary_search_monotonic(arr_inc, 6)}")   # -1

arr_dec = [15, 13, 11, 9, 7, 5, 3, 1]
print(f"\nArray: {arr_dec}")
print(f"Search 9  -> index {ternary_search_monotonic_decreasing(arr_dec, 9)}")   # 3
print(f"Search 15 -> index {ternary_search_monotonic_decreasing(arr_dec, 15)}")  # 0


# ============================================
# PART 2: UNIMODAL ARRAY — Find Peak / Valley
# ============================================

"""
Unimodal = increases then decreases (peak) OR decreases then increases (valley).

    Peak:   [1, 3, 5, 8, 6, 4, 2]   ← increases then decreases
    Valley: [8, 5, 3, 1, 2, 4, 7]   ← decreases then increases

For finding MAXIMUM (peak):
    if arr[mid1] < arr[mid2]: maximum is in right 2/3 → left = mid1 + 1
    else:                      maximum is in left 2/3  → right = mid2 - 1
"""

def find_maximum(arr):
    """
    Find index of maximum element in a unimodal (peak) array.
    Time:  O(log3 n) | Space: O(1)
    """
    left, right = 0, len(arr) - 1

    while right - left > 2:
        mid1 = left + (right - left) // 3
        mid2 = right - (right - left) // 3

        if arr[mid1] < arr[mid2]:
            left = mid1 + 1     # Peak is in right portion
        else:
            right = mid2 - 1    # Peak is in left portion

    return max(range(left, right + 1), key=lambda i: arr[i])


def find_minimum(arr):
    """
    Find index of minimum element in a unimodal (valley) array.
    Time:  O(log3 n) | Space: O(1)
    """
    left, right = 0, len(arr) - 1

    while right - left > 2:
        mid1 = left + (right - left) // 3
        mid2 = right - (right - left) // 3

        if arr[mid1] > arr[mid2]:
            left = mid1 + 1     # Valley is in right portion
        else:
            right = mid2 - 1    # Valley is in left portion

    return min(range(left, right + 1), key=lambda i: arr[i])


# --- Examples ---
print("\n=== Unimodal — Peak ===")
arr_peak = [1, 3, 5, 8, 6, 4, 2]
idx = find_maximum(arr_peak)
print(f"Array: {arr_peak}")
print(f"Peak at index {idx}, value = {arr_peak[idx]}")   # index 3, value 8

arr_peak2 = [1, 2, 3, 4, 5, 4, 3, 2, 1]
idx2 = find_maximum(arr_peak2)
print(f"Array: {arr_peak2}")
print(f"Peak at index {idx2}, value = {arr_peak2[idx2]}")  # index 4, value 5

print("\n=== Unimodal — Valley ===")
arr_valley = [8, 5, 3, 1, 2, 4, 7]
idx3 = find_minimum(arr_valley)
print(f"Array: {arr_valley}")
print(f"Valley at index {idx3}, value = {arr_valley[idx3]}")  # index 3, value 1


# ============================================
# PART 3: CONTINUOUS FUNCTION OPTIMIZATION
# ============================================

"""
Ternary search on a continuous function to find the x that maximizes/minimizes f(x).
Works when f is unimodal (strictly increases then decreases, or vice versa).
"""

def ternary_search_function(f, left, right, precision=1e-9):
    """
    Find x in [left, right] where f(x) is maximum.
    Time:  O(log(range / precision)) | Space: O(1)
    """
    while right - left > precision:
        mid1 = left + (right - left) / 3
        mid2 = right - (right - left) / 3

        if f(mid1) < f(mid2):
            left = mid1
        else:
            right = mid2

    return (left + right) / 2


# --- Examples ---
print("\n=== Continuous Function ===")

# f(x) = -(x-3)^2 + 9  →  maximum at x = 3
f1 = lambda x: -(x - 3) ** 2 + 9
x1 = ternary_search_function(f1, 0, 6)
print(f"f(x) = -(x-3)^2 + 9")
print(f"Maximum at x = {x1:.6f}, f(x) = {f1(x1):.6f}")   # x≈3.0, f≈9.0

# f(x) = x*(10-x)  →  maximum at x = 5
f2 = lambda x: x * (10 - x)
x2 = ternary_search_function(f2, 0, 10)
print(f"\nf(x) = x*(10-x)")
print(f"Maximum at x = {x2:.6f}, f(x) = {f2(x2):.6f}")   # x≈5.0, f≈25.0


# ============================================
# PART 4: RECURSIVE VERSION
# ============================================

def ternary_search_recursive(arr, left, right):
    """
    Recursive ternary search for maximum in unimodal array.
    Time:  O(log3 n) | Space: O(log n) — call stack
    """
    if right - left <= 2:
        return max(range(left, right + 1), key=lambda i: arr[i])

    mid1 = left + (right - left) // 3
    mid2 = right - (right - left) // 3

    if arr[mid1] < arr[mid2]:
        return ternary_search_recursive(arr, mid1 + 1, right)
    else:
        return ternary_search_recursive(arr, left, mid2 - 1)


print("\n=== Recursive ===")
arr_r = [1, 4, 7, 9, 6, 3, 1]
idx_r = ternary_search_recursive(arr_r, 0, len(arr_r) - 1)
print(f"Array: {arr_r}")
print(f"Peak at index {idx_r}, value = {arr_r[idx_r]}")   # index 3, value 9


# ============================================
# SUMMARY: WHEN TO USE WHAT
# ============================================

"""
Array Type          Use                     Algorithm
─────────────────────────────────────────────────────────
Sorted (monotonic)  Find specific element   Binary Search (preferred)
                                            Ternary Search (works too)
Unimodal (peak)     Find maximum            Ternary Search
Unimodal (valley)   Find minimum            Ternary Search
Continuous func     Find max/min of f(x)    Ternary Search
Unsorted            Find element            Linear Search

Binary vs Ternary on monotonic arrays:
  Binary:  O(log2 n), 1 comparison/step  → faster in practice
  Ternary: O(log3 n), 2 comparisons/step → more steps eliminated but
                                           same or slightly worse wall time
  → Prefer binary search for sorted arrays.
  → Use ternary search when the array is unimodal (not just sorted).
"""
