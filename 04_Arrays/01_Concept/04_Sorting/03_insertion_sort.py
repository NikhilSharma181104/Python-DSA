"""Insertion Sort - Playing cards ki tarah sort karo

Steps:
1. Start from index 1 (first element is trivially sorted).
2. Pick the current element as 'key'.
3. Shift all sorted elements greater than key one position to the right.
4. Insert key into the correct position.

Advantages:
- Simple to understand and implement
- Stable sorting algorithm
- In-place sorting (no extra space)
- Adaptive (excellent performance on nearly sorted data)
- Online sorting (can sort data as it arrives)

Disadvantages:
- O(n²) worst case time complexity
- Slow for large or reverse-sorted arrays
- Not suitable for large datasets
"""

def insertion_sort(arr):
    # arr = [12, 11, 13, 5, 6]

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        # i=1: key=11, j=0
        #   arr[0]=12 > 11 → shift: arr[1]=12 → [12,12,13,5,6], j=-1
        #   j<0 → stop, insert key at j+1=0 → [11,12,13,5,6]  ✓

        # i=2: key=13, j=1
        #   arr[1]=12 < 13 → stop immediately
        #   insert key at j+1=2 → [11,12,13,5,6]  ✓ (no change)

        # i=3: key=5, j=2
        #   arr[2]=13 > 5 → shift: arr[3]=13 → [11,12,13,13,6], j=1
        #   arr[1]=12 > 5 → shift: arr[2]=12 → [11,12,12,13,6], j=0
        #   arr[0]=11 > 5 → shift: arr[1]=11 → [11,11,12,13,6], j=-1
        #   j<0 → stop, insert key at j+1=0 → [5,11,12,13,6]  ✓

        # i=4: key=6, j=3
        #   arr[3]=13 > 6 → shift: arr[4]=13 → [5,11,12,13,13], j=2
        #   arr[2]=12 > 6 → shift: arr[3]=12 → [5,11,12,12,13], j=1
        #   arr[1]=11 > 6 → shift: arr[2]=11 → [5,11,11,12,13], j=0
        #   arr[0]=5  < 6 → stop
        #   insert key at j+1=1 → [5,6,11,12,13]  ✓

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr
    # Final output = [5, 6, 11, 12, 13]


print("Insertion Sort:", insertion_sort([12, 11, 13, 5, 6]))
# Time: O(n) best, O(n²) worst, Space: O(1), Stable: Yes
# Use when: Small arrays, nearly sorted data, or online sorting
