# ============================================================
# Two Heaps — Find Median from Data Stream
# ============================================================
# Maintain the median of a growing stream of numbers in O(log n).
#
# Idea: split numbers into two halves
#   - Left half  → Max-Heap  (stores smaller numbers, top = max of left)
#   - Right half → Min-Heap  (stores larger numbers,  top = min of right)
#
# Invariant after each insert:
#   1. All elements in left <= all elements in right
#   2. Sizes differ by at most 1  (left can have one extra)
#
# Stream: [2, 3, 4]
#
#   After 2:  left=[2]       right=[]         median=2.0
#   After 3:  left=[2]       right=[3]        median=2.5
#   After 4:  left=[2,3]     right=[4]        median=3.0
#             (left max-heap stores as [-3,-2], top=-3 → 3)
#
# Median:
#   Odd total  → left top  (left always has the extra element)
#   Even total → avg(left top, right top)
#
# Time:  O(log n) per addNum,  O(1) findMedian
# Space: O(n)
# ============================================================

import heapq


class MedianFinder:

    def __init__(self):
        self.left  = []   # max-heap (store negatives)
        self.right = []   # min-heap

    def add_num(self, num: int) -> None:
        # Step 1: push to left max-heap
        heapq.heappush(self.left, -num)

        # Step 2: balance — left top must be <= right top
        if self.right and (-self.left[0]) > self.right[0]:
            val = -heapq.heappop(self.left)
            heapq.heappush(self.right, val)

        # Step 3: rebalance sizes (left can have at most 1 extra)
        if len(self.left) > len(self.right) + 1:
            val = -heapq.heappop(self.left)
            heapq.heappush(self.right, val)
        elif len(self.right) > len(self.left):
            val = heapq.heappop(self.right)
            heapq.heappush(self.left, -val)

    def find_median(self) -> float:
        if len(self.left) > len(self.right):
            return float(-self.left[0])
        return (-self.left[0] + self.right[0]) / 2.0


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    mf = MedianFinder()
    stream = [2, 3, 4, 1, 5, 6]

    for num in stream:
        mf.add_num(num)
        print(f"  add({num})  →  median = {mf.find_median()}")
    # 2.0, 2.5, 3.0, 2.5, 3.0, 3.5
