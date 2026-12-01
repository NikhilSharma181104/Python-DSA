# ============================================================
# Top K Frequent Elements  (LeetCode 347 - Medium)
# ============================================================
# See 03_Patterns/01_Top_K/02_top_k_frequent.py for full explanation.
# ============================================================
import heapq
from collections import Counter
from typing import List


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    count = Counter(nums)
    return heapq.nlargest(k, count.keys(), key=count.get)


if __name__ == "__main__":
    print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))   # [1, 2]
