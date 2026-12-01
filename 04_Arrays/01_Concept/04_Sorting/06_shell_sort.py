"""Shell Sort - Insertion Sort ka generalized & optimized version (Diminishing Increment Sort)

Core Concept:
Insertion sort mein elements sirf 1 position shift hote hain. Agar sabse chhota element
array ke aakhri mein ho, toh usse shuru mein laane ke liye O(n) shifts lagte hain.
Shell Sort elements ko pehle 'gap' distance par compare aur shift karta hai,
jisse distant elements jaldi sahi jagah ke paas pahunch jaate hain.
Dheere-dheere gap reduce hota hai (e.g., n//2 -> n//4 -> ... -> 1).
Jab gap = 1 hota hai, array almost sorted ho chuki hoti hai,
aur Insertion Sort nearly sorted array par O(n) time mein fast chalta hai!

Steps:
1. Initialize gap = n // 2.
2. Gap distance par elements ka insertion sort karo (gapped insertion sort).
3. Har iteration ke baad gap ko reduce karo (gap //= 2).
4. Jab gap = 1 ho jaye, final standard insertion sort pass hoga aur array complete sort ho jayegi.

Advantages:
- Standard Insertion Sort (O(n²)) se kafi fast hai
- In-place sorting algorithm (O(1) extra auxiliary space)
- Adaptive: already partially sorted array par aur tez chalta hai
- Simple to implement, recursion stack overhead nahi hota (embedded systems friendly)

Disadvantages:
- Unstable sort (equal elements gap swaps ki wajah se apna relative order kho sakte hain)
- Time complexity heavily depend karti hai gap sequence par
- Very large datasets ke liye Quick Sort / Merge Sort (O(n log n)) se slow hai
"""

def shell_sort(arr):
    n = len(arr)
    # arr = [12, 34, 54, 2, 3]
    # n = 5
    gap = n // 2

    # Initial gap = 5 // 2 = 2
    while gap > 0:
        # Gapped insertion sort for this gap size
        for i in range(gap, n):
            key = arr[i]
            j = i

            # Shift earlier gap-sorted elements up until correct location for key is found
            while j >= gap and arr[j - gap] > key:
                arr[j] = arr[j - gap]
                j -= gap

            arr[j] = key

        # --- TRACE FOR arr = [12, 34, 54, 2, 3] ---
        #
        # Pass 1 (gap = 2):
        #   i=2: key=arr[2]=54, j=2
        #        arr[j-gap] = arr[0] = 12 <= 54 → no shift
        #        arr[2] = 54 → [12, 34, 54, 2, 3]
        #
        #   i=3: key=arr[3]=2, j=3
        #        arr[j-gap] = arr[1] = 34 > 2 → shift: arr[3]=34, j=1
        #        j < gap (1 < 2) → stop loop
        #        arr[1] = key = 2 → [12, 2, 54, 34, 3]
        #
        #   i=4: key=arr[4]=3, j=4
        #        arr[j-gap] = arr[2] = 54 > 3 → shift: arr[4]=54, j=2
        #        arr[j-gap] = arr[0] = 12 > 3 → shift: arr[2]=12, j=0
        #        j < gap (0 < 2) → stop loop
        #        arr[0] = key = 3 → [3, 2, 12, 34, 54]
        #
        # Array after gap = 2: [3, 2, 12, 34, 54]
        #
        # Pass 2 (gap = 2 // 2 = 1) -> Standard Insertion Sort:
        #   Array is already nearly sorted: [3, 2, 12, 34, 54]
        #   i=1: key=2, arr[0]=3 > 2 → shift: arr[1]=3, arr[0]=2 → [2, 3, 12, 34, 54]
        #   i=2: key=12, arr[1]=3 < 12 → no shift
        #   i=3: key=34, arr[2]=12 < 34 → no shift
        #   i=4: key=54, arr[3]=34 < 54 → no shift
        #
        # Array after gap = 1: [2, 3, 12, 34, 54]  ✓
        # Next gap = 1 // 2 = 0 → stop!

        gap //= 2

    return arr


def shell_sort_knuth(arr):
    """Shell sort using Knuth's gap sequence: (3^k - 1) / 2 -> 1, 4, 13, 40, 121...

    Time Complexity with Knuth's sequence is O(n^(3/2)) ≈ O(n^1.5).
    """
    n = len(arr)
    gap = 1
    # Calculate initial Knuth gap: 1, 4, 13, 40, ...
    while gap < n // 3:
        gap = 3 * gap + 1

    while gap > 0:
        for i in range(gap, n):
            key = arr[i]
            j = i
            while j >= gap and arr[j - gap] > key:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = key
        gap //= 3

    return arr


# Testing Shell Sort
arr1 = [12, 34, 54, 2, 3]
print("Original Array:        ", arr1)
print("Shell Sort (n//2 gap): ", shell_sort(arr1.copy()))

arr2 = [23, 29, 15, 19, 31, 7, 9, 5, 2]
print("\nOriginal Array:        ", arr2)
print("Shell Sort (Knuth gap):", shell_sort_knuth(arr2.copy()))

# Time Complexity:
# - Best Case:    O(n log n) or O(n) if already sorted
# - Average Case: Depends on gap sequence: O(n^(5/4)) to O(n^(3/2)) ≈ O(n^1.3 - n^1.5)
# - Worst Case:   O(n²) (Shell's original n/2), O(n^(3/2)) (Knuth's sequence)
# Space Complexity: O(1) auxiliary (In-place)
# Stable: No
# Use when: Medium-sized arrays (n < 1000-5000), embedded systems with recursion stack limitations

