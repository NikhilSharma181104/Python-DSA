# ============================================================
# Find Median from Data Stream  (LeetCode 295 - Hard)
# ============================================================
# See 02_Algorithms/02_two_heaps.py for full explanation.
# ============================================================
import heapq


class MedianFinder:
    def __init__(self):
        self.left  = []   # max-heap
        self.right = []   # min-heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.left, -num)
        if self.right and (-self.left[0]) > self.right[0]:
            heapq.heappush(self.right, -heapq.heappop(self.left))
        if len(self.left) > len(self.right) + 1:
            heapq.heappush(self.right, -heapq.heappop(self.left))
        elif len(self.right) > len(self.left):
            heapq.heappush(self.left, -heapq.heappop(self.right))

    def findMedian(self) -> float:
        if len(self.left) > len(self.right):
            return float(-self.left[0])
        return (-self.left[0] + self.right[0]) / 2.0


if __name__ == "__main__":
    mf = MedianFinder()
    for n in [1, 2, 3]:
        mf.addNum(n)
        print(f"  add({n}) → median={mf.findMedian()}")
    # 1.0, 1.5, 2.0
