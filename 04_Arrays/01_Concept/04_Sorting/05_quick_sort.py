"""Quick Sort - Pivot choose karo aur partition karo

Steps:
1. Choose a pivot element (last element used here).
2. Partition: elements < pivot go left, elements > pivot go right, equal go middle.
3. Recursively sort left and right partitions.
4. Concatenate: left + middle + right.

Advantages:
- Fast average case performance O(n log n)
- In-place sorting (space efficient)
- Cache-friendly due to locality of reference
- Widely used in practice and standard libraries

Disadvantages:
- O(n²) worst case time complexity
- Unstable sorting algorithm
- Poor performance on already sorted or reverse sorted data
- Recursion can cause stack overflow for large arrays
"""

def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]
    # arr = [10, 7, 8, 9, 1, 5]
    # pivot = 5 (last element)

    left = []
    middle = []
    right = []

    for x in arr:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            middle.append(x)
        else:
            right.append(x)

    # Partitioning [10,7,8,9,1,5] with pivot=5:
    # x=10: 10>5 → right=[10]
    # x=7:  7>5  → right=[10,7]
    # x=8:  8>5  → right=[10,7,8]
    # x=9:  9>5  → right=[10,7,8,9]
    # x=1:  1<5  → left=[1]
    # x=5:  5==5 → middle=[5]
    # left=[1], middle=[5], right=[10,7,8,9]

    # Recurse:
    # quick_sort([1])     → [1]       (base case)
    # quick_sort([10,7,8,9]):
    #   pivot=9
    #   x=10: right=[10]
    #   x=7:  left=[7]
    #   x=8:  left=[7,8]
    #   x=9:  middle=[9]
    #   quick_sort([7,8]):
    #     pivot=8
    #     x=7: left=[7], x=8: middle=[8]
    #     → [7] + [8] + [] = [7,8]
    #   quick_sort([10]) → [10]
    #   → [7,8] + [9] + [10] = [7,8,9,10]

    # Final: [1] + [5] + [7,8,9,10] = [1,5,7,8,9,10]

    return quick_sort(left) + middle + quick_sort(right)
    # Final output = [1, 5, 7, 8, 9, 10]


def partition(arr, low, high):
    """In-place partition around pivot (last element)."""
    pivot = arr[high]
    # arr=[10,7,8,9,1,5], low=0, high=5, pivot=5

    i = low - 1
    # i = -1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

        # j=0: arr[0]=10 > 5 → no swap,  i=-1
        # j=1: arr[1]=7  > 5 → no swap,  i=-1
        # j=2: arr[2]=8  > 5 → no swap,  i=-1
        # j=3: arr[3]=9  > 5 → no swap,  i=-1
        # j=4: arr[4]=1  ≤ 5 → i=0, swap arr[0]↔arr[4] → [1,7,8,9,10,5]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    # swap arr[1]↔arr[5] → [1,5,8,9,10,7]
    # pivot 5 is now at index 1 ✓

    return i + 1
    # returns pivot index = 1


def quick_sort_inplace(arr, low, high):
    """In-place quick sort."""
    if low < high:
        pi = partition(arr, low, high)
        # pi=1 → [1,5,8,9,10,7]
        # quick_sort_inplace(arr, 0, 0) → base case (single element)
        # quick_sort_inplace(arr, 2, 5):
        #   partition([8,9,10,7], pivot=7):
        #     j=2: 8>7 → no swap
        #     j=3: 9>7 → no swap
        #     j=4: 10>7 → no swap
        #     swap arr[2]↔arr[5] → [1,5,7,9,10,8]
        #     pi=2
        #   quick_sort_inplace(arr, 2, 1) → base case
        #   quick_sort_inplace(arr, 3, 5):
        #     partition([9,10,8], pivot=8):
        #       j=3: 9>8 → no swap
        #       j=4: 10>8 → no swap
        #       swap arr[3]↔arr[5] → [1,5,7,8,10,9]
        #       pi=3
        #     quick_sort_inplace(arr, 3, 2) → base case
        #     quick_sort_inplace(arr, 4, 5):
        #       partition([10,9], pivot=9):
        #         j=4: 10>9 → no swap
        #         swap arr[4]↔arr[5] → [1,5,7,8,9,10]
        #         pi=4
        #       → base cases → done ✓
        quick_sort_inplace(arr, low, pi - 1)
        quick_sort_inplace(arr, pi + 1, high)
    return arr
    # Final output = [1, 5, 7, 8, 9, 10]


print("Quick Sort:", quick_sort([10, 7, 8, 9, 1, 5]))
numbers = [10, 7, 8, 9, 1, 5]
print("Quick Sort In-place:", quick_sort_inplace(numbers, 0, len(numbers) - 1))
# Time: O(n log n) avg, O(n²) worst, Space: O(log n) recursion, Stable: No
# Use when: General purpose sorting, average performance matters
