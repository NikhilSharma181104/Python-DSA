# ============================================================
# Task Scheduler  (LeetCode 621 - Medium)
# ============================================================
# Given tasks (letters) and a cooldown n, find the minimum
# intervals needed to finish all tasks.
# Same task must be at least n intervals apart.
# Can insert idle slots.
#
# tasks = ["A","A","A","B","B","B"],  n=2
# One valid order: A B idle A B idle A B  →  8 intervals
#
# Greedy: at each slot, pick the most frequent task that
# is NOT in cooldown. A max-heap (by frequency) gives the
# most frequent in O(log k) where k = unique tasks.
#
# Use a cooldown queue: (freq, available_at_time)
#
# Time:  O(m log k)  where m=total tasks, k=unique tasks
# Space: O(k)
# ============================================================

import heapq
from collections import Counter, deque
from typing import List


def least_interval(tasks: List[str], n: int) -> int:
    count = Counter(tasks)
    # Max-heap: store negative frequencies
    max_heap = [-freq for freq in count.values()]
    heapq.heapify(max_heap)

    time = 0
    cooldown_queue = deque()   # (neg_freq_remaining, available_at_time)

    while max_heap or cooldown_queue:
        time += 1

        # Re-add tasks whose cooldown has expired
        if cooldown_queue and cooldown_queue[0][1] <= time:
            freq, _ = cooldown_queue.popleft()
            heapq.heappush(max_heap, freq)

        if max_heap:
            freq = heapq.heappop(max_heap) + 1   # +1 because stored as negative
            if freq < 0:   # still has remaining count
                cooldown_queue.append((freq, time + n + 1))
        # else: idle slot (time still increments)

    return time


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print(least_interval(["A","A","A","B","B","B"], 2))   # 8
    print(least_interval(["A","A","A","B","B","B"], 0))   # 6
    print(least_interval(["A","A","A","A","A","A","B","C","D","E","F","G"], 2))  # 16
