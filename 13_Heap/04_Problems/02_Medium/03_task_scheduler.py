# ============================================================
# Task Scheduler  (LeetCode 621 - Medium)
# ============================================================
# See 03_Patterns/02_Greedy_Heap/01_task_scheduler.py for full explanation.
# ============================================================
import heapq
from collections import Counter, deque
from typing import List


def least_interval(tasks: List[str], n: int) -> int:
    count = Counter(tasks)
    max_heap = [-freq for freq in count.values()]
    heapq.heapify(max_heap)
    time = 0
    queue = deque()

    while max_heap or queue:
        time += 1
        if queue and queue[0][1] <= time:
            freq, _ = queue.popleft()
            heapq.heappush(max_heap, freq)
        if max_heap:
            freq = heapq.heappop(max_heap) + 1
            if freq < 0:
                queue.append((freq, time + n + 1))
    return time


if __name__ == "__main__":
    print(least_interval(["A","A","A","B","B","B"], 2))   # 8
