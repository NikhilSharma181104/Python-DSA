# ============================================================
# Top K Frequent Elements  (LeetCode 347 - Medium)
# ============================================================
# Given nums and k, return the k most frequent elements.
# nums = [1,1,1,2,2,3],  k=2  →  [1, 2]
#
# Steps:
#   1. Count frequencies using a HashMap       O(n)
#   2. Use min-heap of size k on (freq, num)   O(n log k)
#      Heap stores the k most frequent seen
#
# Time:  O(n log k)   Space: O(n) for count + O(k) for heap
# ============================================================

import heapq
from collections import Counter
from typing import List


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    # Step 1: count frequencies
    count = Counter(nums)   # {num: frequency}

    # Step 2: min-heap of size k, keyed by frequency
    min_heap = []
    for num, freq in count.items():
        heapq.heappush(min_heap, (freq, num))
        if len(min_heap) > k:
            heapq.heappop(min_heap)   # remove least frequent

    return [num for freq, num in min_heap]


# ----------------------------------------------------------
# Alternative: bucket sort  O(n) time
# Frequency can only be 1..n, so use index as frequency
# ----------------------------------------------------------
def top_k_frequent_bucket(nums: List[int], k: int) -> List[int]:
    count = Counter(nums)
    buckets = [[] for _ in range(len(nums) + 1)]   # index = frequency

    for num, freq in count.items():
        buckets[freq].append(num)

    result = []
    for freq in range(len(buckets) - 1, 0, -1):   # high freq first
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:
                return result
    return result


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))        # [1, 2]
    print(top_k_frequent([1], 1))                         # [1]
    print(top_k_frequent_bucket([1, 1, 1, 2, 2, 3], 2))  # [1, 2]
