# ============================================================
# Task Scheduler  (LeetCode 621 - Medium)
# ============================================================
# Given tasks (A-Z) and cooldown n, find minimum intervals
# to finish all tasks. Same task must be n slots apart.
# Idle slots count as intervals.
#
# Greedy / Math approach:
#   Let max_freq = highest task frequency.
#   Let max_count = number of tasks with max_freq.
#   Formula: max((max_freq - 1) * (n + 1) + max_count, len(tasks))
#
#   Intuition: arrange the most frequent task in "slots" of (n+1).
#   Other tasks fill the gaps. If enough variety → no idle needed.
#
# tasks=["A","A","A","B","B","B"], n=2
#   freq: A=3, B=3  →  max_freq=3, max_count=2
#   (3-1)*(2+1)+2 = 8
#   len=6
#   Answer: max(8,6) = 8
#   Layout: A B _ A B _ A B
#
# tasks=["A","A","A","B","B","B","C","C","C"], n=2
#   max_freq=3, max_count=3
#   (3-1)*(2+1)+3 = 9
#   len=9 → Answer: 9 (no idle needed: A B C A B C A B C)
#
# Time: O(n)  Space: O(1) (only 26 task types)
# ============================================================

from collections import Counter
from typing import List


def least_interval(tasks: List[str], n: int) -> int:
    """
    >>> least_interval(["A","A","A","B","B","B"], 2)
    8
    >>> least_interval(["A","A","A","B","B","B","C","C","C"], 2)
    9
    >>> least_interval(["A","A","A","B","B","B"], 0)
    6
    >>> least_interval(["A"], 10)
    1
    """
    freq      = Counter(tasks)
    max_freq  = max(freq.values())
    max_count = sum(1 for f in freq.values() if f == max_freq)

    # Formula: slots from most-frequent task pattern vs actual task count
    return max((max_freq - 1) * (n + 1) + max_count, len(tasks))


# ----------------------------------------------------------
# Simulation approach (for understanding)
# ----------------------------------------------------------
import heapq
from collections import deque


def least_interval_simulation(tasks: List[str], n: int) -> int:
    """
    Simulation using max-heap + cooldown queue.
    Same result as the formula; included for clarity.
    """
    freq  = Counter(tasks)
    heap  = [-f for f in freq.values()]
    heapq.heapify(heap)
    time  = 0
    queue: deque = deque()   # (neg_freq, available_at_time)

    while heap or queue:
        time += 1
        if queue and queue[0][1] <= time:
            heapq.heappush(heap, queue.popleft()[0])
        if heap:
            f = heapq.heappop(heap) + 1   # decrement count
            if f < 0:
                queue.append((f, time + n + 1))

    return time


if __name__ == "__main__":
    cases = [
        (["A","A","A","B","B","B"],             2, 8),
        (["A","A","A","B","B","B","C","C","C"], 2, 9),
        (["A","A","A","B","B","B"],             0, 6),
        (["A"],                                10, 1),
        (["A","A","A","A","A","A","B","C","D","E","F","G"], 2, 16),
    ]
    print("=== Formula approach ===")
    for tasks, n, exp in cases:
        r = least_interval(tasks, n)
        print(f"  tasks={tasks}, n={n} → {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Simulation approach ===")
    for tasks, n, exp in cases:
        r = least_interval_simulation(tasks, n)
        print(f"  tasks={tasks}, n={n} → {r}  {'✓' if r==exp else '✗'}")
