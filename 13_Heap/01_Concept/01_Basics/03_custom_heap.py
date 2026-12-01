# ============================================================
# Custom Heap — Tuples, Objects, Max-Heap
# ============================================================
# heapq only supports min-heap on comparable items.
# These patterns handle:
#   1. Tuples  — (priority, value) for ordered access
#   2. Max-heap — negate numeric values
#   3. Custom objects — use __lt__ or wrap in tuple
# ============================================================

import heapq
from dataclasses import dataclass, field
from typing import Any


# ----------------------------------------------------------
# Pattern 1: Tuple heap — (priority, data)
# heapq compares tuples element by element
# ----------------------------------------------------------
def demo_tuple_heap():
    print("=== Tuple Heap (priority queue) ===")
    h = []
    tasks = [(3, "low priority task"),
             (1, "urgent task"),
             (2, "medium task")]

    for priority, task in tasks:
        heapq.heappush(h, (priority, task))

    while h:
        p, t = heapq.heappop(h)
        print(f"  priority={p}: {t}")


# ----------------------------------------------------------
# Pattern 2: Max-heap — negate all values
# ----------------------------------------------------------
def demo_max_heap():
    print("\n=== Max-Heap (negate trick) ===")
    nums = [3, 1, 7, 4, 9, 2]
    h = []
    for n in nums:
        heapq.heappush(h, -n)   # store negative

    print("  largest first:")
    while h:
        print(f"  {-heapq.heappop(h)}", end=" ")  # negate back on pop
    print()


# ----------------------------------------------------------
# Pattern 3: Custom object — use (key, tiebreak, obj)
# Never put raw objects unless __lt__ is defined.
# Safest: (sort_key, index, obj) — index breaks ties
# ----------------------------------------------------------
@dataclass
class Job:
    name: str
    duration: int

def demo_object_heap():
    print("\n=== Object Heap (safe tuple wrapping) ===")
    jobs = [Job("build", 5), Job("test", 2), Job("deploy", 8), Job("lint", 2)]
    h = []

    for i, job in enumerate(jobs):
        # (duration, index, job) — index prevents comparison of Job objects
        heapq.heappush(h, (job.duration, i, job))

    while h:
        duration, _, job = heapq.heappop(h)
        print(f"  {job.name} (duration={duration})")


# ----------------------------------------------------------
# Pattern 4: Max-heap with tuples — negate the key
# ----------------------------------------------------------
def demo_max_tuple_heap():
    print("\n=== Max-Heap with Tuples ===")
    scores = [("Alice", 85), ("Bob", 92), ("Carol", 78)]
    h = []
    for name, score in scores:
        heapq.heappush(h, (-score, name))   # negate score for max-heap

    while h:
        neg_score, name = heapq.heappop(h)
        print(f"  {name}: {-neg_score}")   # highest score first


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    demo_tuple_heap()
    demo_max_heap()
    demo_object_heap()
    demo_max_tuple_heap()
