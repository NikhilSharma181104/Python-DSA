"""Counting Sort - Count occurrences, O(n+k) for limited range

Steps:
1. Find the maximum value in the array (assumes non-negative integers).
2. Create a counting array of size max+1 and count occurrences.
3. Convert counts to positions (cumulative sum) or simply expand values.
4. Build the sorted output using the counts.

Input requirements:
- Works on non-negative integers only.
- Best when the value range is small (k is small).

Advantages:
- Linear time complexity O(n+k) when range k is small
- Stable sorting algorithm
- Very fast when the range of input values is known and small

Disadvantages:
- Requires known integer range of input values
- O(k) space complexity where k can be very large
- Not suitable for sorting non-integer or large-range data
"""

def counting_sort(arr):
    """Counting sort that supports negative, zero, and positive integers."""

    # [4, -2, 2, -8, 3, 0, 1]

    if not arr:
        return arr  

    min_val = min(arr) # min_val = -8
    max_val = max(arr) # max_val = 4

    # Shift values so that the smallest number becomes 0
    offset = -min_val if min_val < 0 else 0  # offset = 8

    size = max_val + offset + 1  # size = 4 + 8 + 1 = 13
    # count index range → 0 to 12

    count = [0] * size  
    # count = [0,0,0,0,0,0,0,0,0,0,0,0,0]

    for num in arr:
        count[num + offset] += 1

        # Step-by-step:
        # num = 4   → index = 4+8=12 → count[12]=1
        # count = [0,0,0,0,0,0,0,0,0,0,0,0,1]

        # num = -2  → index = -2+8=6 → count[6]=1
        # count = [0,0,0,0,0,0,1,0,0,0,0,0,1]

        # num = 2   → index = 2+8=10 → count[10]=1
        # count = [0,0,0,0,0,0,1,0,0,0,1,0,1]

        # num = -8  → index = -8+8=0 → count[0]=1
        # count = [1,0,0,0,0,0,1,0,0,0,1,0,1]

        # num = 3   → index = 3+8=11 → count[11]=1
        # count = [1,0,0,0,0,0,1,0,0,0,1,1,1]

        # num = 0   → index = 0+8=8 → count[8]=1
        # count = [1,0,0,0,0,0,1,0,1,0,1,1,1]

        # num = 1   → index = 1+8=9 → count[9]=1
        # count = [1,0,0,0,0,0,1,0,1,1,1,1,1]

    result = []  
    # result = []

    for i, freq in enumerate(count):
        result.extend([i - offset] * freq)

        # enumerate(count):
        # i=0, freq=1  → add [-8]
        # result = [-8]

        # i=1–5, freq=0 → no change

        # i=6, freq=1 → add [-2]
        # result = [-8, -2]

        # i=7, freq=0 → no change

        # i=8, freq=1 → add [0]
        # result = [-8, -2, 0]

        # i=9, freq=1 → add [1]
        # result = [-8, -2, 0, 1]

        # i=10, freq=1 → add [2]
        # result = [-8, -2, 0, 1, 2]

        # i=11, freq=1 → add [3]
        # result = [-8, -2, 0, 1, 2, 3]

        # i=12, freq=1 → add [4]
        # result = [-8, -2, 0, 1, 2, 3, 4]

    return result  
    # Final output = [-8, -2, 0, 1, 2, 3, 4]


print("Counting Sort (with negatives):", counting_sort([4, 2, 2, 8, 3, 0, 1]))
print("Counting Sort (with negatives):", counting_sort([4, -2, 2, -8, 3, 0, 1]))
# Time: O(n+k), Space: O(k), Stable: Yes
# Use when: Range is small and includes negatives
