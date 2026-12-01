"""Selection Sort - Har pass mein minimum element dhundo aur sahi position pe rakho

Steps:
1. Start with the full unsorted array.
2. Find the minimum element in the unsorted region.
3. Swap it with the first element of the unsorted region.
4. Move the boundary one step right and repeat.

Advantages:
- Simple to understand and implement
- In-place sorting (no extra space)
- Performs minimum number of swaps (good when memory writes are expensive)

Disadvantages:
- Always O(n²) time complexity (even for nearly sorted arrays)
- Unstable sorting algorithm
- Not adaptive
"""

def selection_sort(arr):
    n = len(arr)
    # arr = [64, 25, 12, 22, 11]
    # n = 5

    for i in range(n):
        min_idx = i
        # i=0: min_idx=0 (arr[0]=64)

        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j

            # --- Pass i=0: find min in [64,25,12,22,11] ---
            # j=1: 25<64 → min_idx=1
            # j=2: 12<25 → min_idx=2
            # j=3: 22>12 → no change
            # j=4: 11<12 → min_idx=4
            # min_idx=4 (value=11)

            # --- Pass i=1: find min in [25,12,22,64] ---
            # j=2: 12<25 → min_idx=2
            # j=3: 22>12 → no change
            # j=4: 64>12 → no change
            # min_idx=2 (value=12)

            # --- Pass i=2: find min in [25,22,64] ---
            # j=3: 22<25 → min_idx=3
            # j=4: 64>22 → no change
            # min_idx=3 (value=22)

            # --- Pass i=3: find min in [25,64] ---
            # j=4: 64>25 → no change
            # min_idx=3 (value=25)

        arr[i], arr[min_idx] = arr[min_idx], arr[i]

        # After swap i=0: arr[0]↔arr[4] → [11,25,12,22,64]  ✓ 11 placed
        # After swap i=1: arr[1]↔arr[2] → [11,12,25,22,64]  ✓ 12 placed
        # After swap i=2: arr[2]↔arr[3] → [11,12,22,25,64]  ✓ 22 placed
        # After swap i=3: arr[3]↔arr[3] → [11,12,22,25,64]  ✓ 25 placed (no-op)
        # i=4: only one element left → already in place ✓

    return arr
    # Final output = [11, 12, 22, 25, 64]


print("Selection Sort:", selection_sort([64, 25, 12, 22, 11]))
# Time: O(n²), Space: O(1), Stable: No
# Use when: Small arrays, memory writes are expensive
