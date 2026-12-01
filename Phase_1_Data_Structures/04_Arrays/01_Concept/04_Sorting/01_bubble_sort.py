"""Bubble Sort - Adjacent elements compare karo aur swap karo

Steps:
1. Start from the first element, compare adjacent pairs.
2. If left > right, swap them.
3. After each pass, the largest unsorted element "bubbles up" to its correct position.
4. Repeat n-1 times (each pass reduces the unsorted region by 1).

Advantages:
- Simple to understand and implement
- Stable sorting algorithm
- In-place sorting (no extra space)
- Adaptive with optimization (stops early if already sorted)

Disadvantages:
- Very slow for large arrays (O(n²) time)
- Performs many unnecessary swaps
- Not efficient for real-world applications
"""

def bubble_sort(arr):
    n = len(arr)
    # arr = [64, 34, 25, 12, 22, 11, 90]
    # n = 7

    for i in range(n):
        # i=0: compare indices 0..5 (last 0 elements already sorted)
        # i=1: compare indices 0..4 (last 1 element already sorted)
        # ...

        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

            # --- Pass i=0 (full pass) ---
            # j=0: 64>34 → swap → [34,64,25,12,22,11,90]
            # j=1: 64>25 → swap → [34,25,64,12,22,11,90]
            # j=2: 64>12 → swap → [34,25,12,64,22,11,90]
            # j=3: 64>22 → swap → [34,25,12,22,64,11,90]
            # j=4: 64>11 → swap → [34,25,12,22,11,64,90]
            # j=5: 64<90 → no swap → [34,25,12,22,11,64,90]
            # After pass 0: 90 is in correct position ✓

            # --- Pass i=1 ---
            # j=0: 34>25 → swap → [25,34,12,22,11,64,90]
            # j=1: 34>12 → swap → [25,12,34,22,11,64,90]
            # j=2: 34>22 → swap → [25,12,22,34,11,64,90]
            # j=3: 34>11 → swap → [25,12,22,11,34,64,90]
            # j=4: 34<64 → no swap → [25,12,22,11,34,64,90]
            # After pass 1: 64,90 in correct positions ✓

            # --- Pass i=2 ---
            # j=0: 25>12 → swap → [12,25,22,11,34,64,90]
            # j=1: 25>22 → swap → [12,22,25,11,34,64,90]
            # j=2: 25>11 → swap → [12,22,11,25,34,64,90]
            # j=3: 25<34 → no swap → [12,22,11,25,34,64,90]
            # After pass 2: 34,64,90 in correct positions ✓

            # --- Pass i=3 ---
            # j=0: 12<22 → no swap → [12,22,11,25,34,64,90]
            # j=1: 22>11 → swap → [12,11,22,25,34,64,90]
            # j=2: 22<25 → no swap → [12,11,22,25,34,64,90]
            # After pass 3: 25,34,64,90 in correct positions ✓

            # --- Pass i=4 ---
            # j=0: 12>11 → swap → [11,12,22,25,34,64,90]
            # j=1: 12<22 → no swap → [11,12,22,25,34,64,90]
            # After pass 4: 22,25,34,64,90 in correct positions ✓

            # --- Pass i=5 ---
            # j=0: 11<12 → no swap → [11,12,22,25,34,64,90]
            # After pass 5: array fully sorted ✓

    return arr
    # Final output = [11, 12, 22, 25, 34, 64, 90]


print("Bubble Sort:", bubble_sort([64, 34, 25, 12, 22, 11, 90]))
# Time: O(n²), Space: O(1), Stable: Yes


def bubble_sort_optimized(arr):
    """Optimized: stop early if no swaps occurred in a pass (already sorted)."""
    n = len(arr)
    # arr = [1, 2, 3, 4, 5]
    # n = 5

    for i in range(n):
        swapped = False
        # swapped = False

        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

            # --- Pass i=0 ---
            # j=0: 1<2 → no swap
            # j=1: 2<3 → no swap
            # j=2: 3<4 → no swap
            # j=3: 4<5 → no swap
            # swapped is still False → break early!

        if not swapped:
            break
        # Array was already sorted → exits after 1 pass instead of 4

    return arr
    # Final output = [1, 2, 3, 4, 5]


print("Bubble Sort Optimized:", bubble_sort_optimized([1, 2, 3, 4, 5]))
# Time: O(n) best case (already sorted), O(n²) worst, Space: O(1), Stable: Yes
# Use when: Small arrays, nearly sorted data, or educational purposes
