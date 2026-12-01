"""Bucket Sort - Elements ko buckets mein distribute karo, phir sort karo

Steps:
1. Create n empty buckets (n = length of array).
2. Calculate the range: bucket_range = (max - min) / n.
3. Distribute each element into a bucket: index = (num - min) / bucket_range.
4. Sort each individual bucket (using Python's built-in sort).
5. Concatenate all buckets to get the final sorted array.

Input requirements:
- Works best for uniformly distributed data.
- Handles any numeric data (integers or floats).

Advantages:
- Linear average case time complexity O(n+k)
- Stable sorting algorithm
- Good performance for uniformly distributed data

Disadvantages:
- O(n²) worst case time complexity (all elements in one bucket)
- Performance heavily depends on data distribution
- Space overhead for bucket arrays
"""

def bucket_sort(arr):
    if not arr:
        return arr

    bucket_count = len(arr) # 7
    max_val = max(arr) # 0.52
    min_val = min(arr) # 0.23
    # arr = [0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51]
    # bucket_count = 7
    # max_val = 0.52, min_val = 0.23

    bucket_range = (max_val - min_val) / bucket_count
    # bucket_range = (0.52 - 0.23) / 7 = 0.29 / 7 ≈ 0.0414

    buckets = [[] for _ in range(bucket_count)]
    # buckets = [[], [], [], [], [], [], []]  (7 empty buckets)

    # arr = [0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51]
    for num in arr:
        index = int((num - min_val) / bucket_range)
        if index == bucket_count:
            index -= 1
        buckets[index].append(num)

    # Distributing elements (index = int((num - 0.23) / 0.0414)):
    # num=0.42: index=int(0.19/0.0414)=int(4.59)=4 → buckets[4]=[0.42]
    # num=0.32: index=int(0.09/0.0414)=int(2.17)=2 → buckets[2]=[0.32]
    # num=0.23: index=int(0.00/0.0414)=int(0.00)=0 → buckets[0]=[0.23]
    # num=0.52: index=int(0.29/0.0414)=int(7.00)=7 → clamped to 6 → buckets[6]=[0.52]
    # num=0.25: index=int(0.02/0.0414)=int(0.48)=0 → buckets[0]=[0.23,0.25]
    # num=0.47: index=int(0.24/0.0414)=int(5.80)=5 → buckets[5]=[0.47]
    # num=0.51: index=int(0.28/0.0414)=int(6.76)=6 → buckets[6]=[0.52,0.51]
    #
    # buckets after distribution:
    # [0]: [0.23, 0.25]
    # [1]: []
    # [2]: [0.32]
    # [3]: []
    # [4]: [0.42]
    # [5]: [0.47]
    # [6]: [0.52, 0.51]

    result = []
    for bucket in buckets:
        result.extend(sorted(bucket))

    # Sorting each bucket and concatenating:
    # sorted([0.23,0.25]) → [0.23,0.25] → result=[0.23,0.25]
    # sorted([])          → []           → result=[0.23,0.25]
    # sorted([0.32])      → [0.32]       → result=[0.23,0.25,0.32]
    # sorted([])          → []           → result=[0.23,0.25,0.32]
    # sorted([0.42])      → [0.42]       → result=[0.23,0.25,0.32,0.42]
    # sorted([0.47])      → [0.47]       → result=[0.23,0.25,0.32,0.42,0.47]
    # sorted([0.52,0.51]) → [0.51,0.52]  → result=[0.23,0.25,0.32,0.42,0.47,0.51,0.52]

    return result
    # Final output = [0.23, 0.25, 0.32, 0.42, 0.47, 0.51, 0.52]

arr = [0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51]
print("Original array:", arr)
print("Sorted array:  ", bucket_sort(arr))
# Time: O(n+k) average, O(n²) worst, Space: O(n), Stable: Yes
# Use when: Uniformly distributed floats or integers, range is known
