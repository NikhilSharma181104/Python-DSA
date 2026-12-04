"""Radix Sort - Digit by digit sort karo (least significant to most significant)

Steps:
1. Find the maximum number to determine the number of digit passes needed.
2. For each digit position (1s, 10s, 100s, ...):
   a. Use stable counting sort based on that digit.
   b. Rebuild the array in that digit's sorted order.
3. After all digit passes, array is fully sorted.

Input requirements:
- Works best on non-negative integers.
- Requires a stable sort (counting sort) as a subroutine.

Advantages:
- Linear time O(d×n) for fixed number of digits d
- Stable sorting algorithm
- Efficient for sorting large datasets with fixed-length keys

Disadvantages:
- Requires fixed-length keys (all numbers must have same digit length)
- More complex implementation than comparison-based sorts
- Space overhead for counting arrays
"""

def counting_sort_for_radix(arr, exp):

    # [170, 45, 75, 90, 802, 24, 2, 66]

    n = len(arr) # 8
    output = [0] * n  # [0,0,0,0,0,0,0,0]
    count  = [0] * 10
    # exp=1 (1s digit), arr=[170,45,75,90,802,24,2,66]

    # Step 1: Count occurrences
    for i in range(n):
        count[(arr[i] // exp) % 10] += 1

    # exp=1 → extract 1s digits: 0,5,5,0,2,4,2,6
    # count after loop:
    # digit: 0  1  2  3  4  5  6  7  8  9
    # count:[2, 0, 2, 0, 1, 2, 1, 0, 0, 0]
    # (170→0, 90→0, 802→2, 2→2, 24→4, 45→5, 75→5, 66→6)

    # Step 2: Convert to cumulative count
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Cumulative count (positions):
    # digit: 0  1  2  3  4  5  6  7  8  9
    # count:[2, 2, 4, 4, 5, 7, 8, 8, 8, 8]

    # Step 3: Build output (stable)
    for i in range(n - 1, -1, -1):
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1

    # Build output (right to left for stability):
    # i=7: arr[7]=66,  digit=6, pos=count[6]-1=7 → output[7]=66,  count[6]=7
    # i=6: arr[6]=2,   digit=2, pos=count[2]-1=3 → output[3]=2,   count[2]=3
    # i=5: arr[5]=24,  digit=4, pos=count[4]-1=4 → output[4]=24,  count[4]=4
    # i=4: arr[4]=802, digit=2, pos=count[2]-1=2 → output[2]=802, count[2]=2
    # i=3: arr[3]=90,  digit=0, pos=count[0]-1=1 → output[1]=90,  count[0]=1
    # i=2: arr[2]=75,  digit=5, pos=count[5]-1=6 → output[6]=75,  count[5]=6
    # i=1: arr[1]=45,  digit=5, pos=count[5]-1=5 → output[5]=45,  count[5]=5
    # i=0: arr[0]=170, digit=0, pos=count[0]-1=0 → output[0]=170, count[0]=0
    # output after exp=1: [170,90,802,2,24,45,75,66]

    # Step 4: Copy back
    for i in range(n):
        arr[i] = output[i]


def radix_sort(arr):
    if not arr:
        return arr

    max_val = max(arr)
    # arr = [170, 45, 75, 90, 802, 24, 2, 66]
    # max_val = 802 → 3 digits → 3 passes needed

    exp = 1
    while max_val // exp > 0:
        counting_sort_for_radix(arr, exp)
        exp *= 10

    # Pass 1 (exp=1,  1s digit):   [170,90,802,2,24,45,75,66]
    # Pass 2 (exp=10, 10s digit):
    #   digits: 7,9,0,0,2,4,7,6
    #   → [802,2,24,45,66,170,75,90]
    # Pass 3 (exp=100, 100s digit):
    #   digits: 8,0,0,0,0,1,0,0
    #   → [2,24,45,66,75,90,170,802]

    return arr
    # Final output = [2, 24, 45, 66, 75, 90, 170, 802]

arr = [170, 45, 75, 90, 802, 24, 2, 66]
print("Original array:", arr)
print("Sorted array:  ", radix_sort(arr))
# Time: O(d*n), Space: O(n+k), Stable: Yes
# Use when: Large dataset of integers with similar digit lengths
