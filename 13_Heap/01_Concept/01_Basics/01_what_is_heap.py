# ============================================================
# What is a Heap?
# ============================================================
# A complete binary tree stored as an array.
# Min-Heap: parent <= children  →  root is always minimum
# Max-Heap: parent >= children  →  root is always maximum
#
# Python's heapq is a MIN-HEAP.
# For max-heap: negate the values.
# ============================================================

import heapq


# ----------------------------------------------------------
# 1. Basic heapq operations
# ----------------------------------------------------------
def demo_min_heap():
    print("=== Min-Heap ===")
    h = []
    for val in [5, 2, 8, 1, 9, 3]:
        heapq.heappush(h, val)
        print(f"  push({val}) → heap: {h}")

    print(f"\n  peek min: {h[0]}")

    print("\n  popping all:")
    while h:
        print(f"  pop → {heapq.heappop(h)}")   # always smallest first


def demo_max_heap():
    print("\n=== Max-Heap (negate trick) ===")
    h = []
    for val in [5, 2, 8, 1, 9, 3]:
        heapq.heappush(h, -val)   # store negative

    print("  popping all (largest first):")
    while h:
        print(f"  pop → {-heapq.heappop(h)}")  # negate back


def demo_heapify():
    print("\n=== heapify (O(n)) ===")
    arr = [5, 3, 8, 1, 9, 2]
    print(f"  before: {arr}")
    heapq.heapify(arr)
    print(f"  after:  {arr}")   # valid min-heap, not fully sorted
    print(f"  min:    {arr[0]}")


def demo_heap_with_tuples():
    print("\n=== Heap with Tuples (priority, value) ===")
    h = []
    tasks = [("low", 3, "clean"), ("high", 1, "fix bug"), ("med", 2, "review")]
    for priority, order, task in tasks:
        # Sort by priority string then by order
        heapq.heappush(h, (priority, order, task))

    while h:
        print(f"  {heapq.heappop(h)}")


# ----------------------------------------------------------
# Index relationships in array representation
# ----------------------------------------------------------
def show_array_representation():
    print("\n=== Array Representation ===")
    heap = [1, 3, 2, 7, 4, 6, 5]
    print(f"  heap array: {heap}")
    for i in range(len(heap)):
        left  = 2 * i + 1
        right = 2 * i + 2
        parent = (i - 1) // 2 if i > 0 else None
        l = heap[left]  if left  < len(heap) else None
        r = heap[right] if right < len(heap) else None
        p = heap[parent] if parent is not None else None
        print(f"  index {i} (val={heap[i]}): parent={p}, left={l}, right={r}")


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    demo_min_heap()
    demo_max_heap()
    demo_heapify()
    demo_heap_with_tuples()
    show_array_representation()
