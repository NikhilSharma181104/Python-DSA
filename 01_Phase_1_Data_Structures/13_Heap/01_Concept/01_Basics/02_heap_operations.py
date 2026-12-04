# ============================================================
# Heap Operations — Manual Implementation
# ============================================================
# Understanding HOW push/pop work internally.
# Real code always uses heapq — this is for learning only.
#
# Sift Up   (push): new element at end, bubble UP until valid
# Sift Down (pop):  remove root, put last element at top,
#                   bubble DOWN until valid
# ============================================================


class MinHeap:
    """Manual min-heap implementation to show the mechanics."""

    def __init__(self):
        self.data = []

    def push(self, val: int) -> None:
        self.data.append(val)
        self._sift_up(len(self.data) - 1)

    def pop(self) -> int:
        if len(self.data) == 1:
            return self.data.pop()
        min_val = self.data[0]
        self.data[0] = self.data.pop()   # move last to root
        self._sift_down(0)
        return min_val

    def peek(self) -> int:
        return self.data[0]

    def __len__(self):
        return len(self.data)

    # ----------------------------------------------------------
    # Sift Up — used after push
    # New node at index i: swap with parent while smaller
    # ----------------------------------------------------------
    def _sift_up(self, i: int) -> None:
        while i > 0:
            parent = (i - 1) // 2
            if self.data[i] < self.data[parent]:
                self.data[i], self.data[parent] = self.data[parent], self.data[i]
                i = parent
            else:
                break   # heap property restored

    # ----------------------------------------------------------
    # Sift Down — used after pop
    # Node at index i: swap with smaller child while larger
    # ----------------------------------------------------------
    def _sift_down(self, i: int) -> None:
        n = len(self.data)
        while True:
            smallest = i
            left  = 2 * i + 1
            right = 2 * i + 2

            if left < n and self.data[left] < self.data[smallest]:
                smallest = left
            if right < n and self.data[right] < self.data[smallest]:
                smallest = right

            if smallest == i:
                break   # heap property satisfied

            self.data[i], self.data[smallest] = self.data[smallest], self.data[i]
            i = smallest

    # ----------------------------------------------------------
    # Heapify — build heap from unordered list  O(n)
    # Start from last internal node, sift down each
    # ----------------------------------------------------------
    @classmethod
    def heapify(cls, arr: list) -> "MinHeap":
        h = cls()
        h.data = arr[:]
        # Last internal node = (n//2 - 1), sift down from there to 0
        for i in range(len(h.data) // 2 - 1, -1, -1):
            h._sift_down(i)
        return h


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Manual MinHeap push/pop ===")
    h = MinHeap()
    for v in [5, 2, 8, 1, 9, 3]:
        h.push(v)
        print(f"  push({v}) → {h.data}")

    print("\n  popping:")
    while h:
        print(f"  pop → {h.pop()}")   # 1 2 3 5 8 9

    print("\n=== Heapify ===")
    arr = [5, 3, 8, 1, 9, 2]
    h2 = MinHeap.heapify(arr)
    print(f"  heapified: {h2.data}")
    print("  popping:", end=" ")
    while h2:
        print(h2.pop(), end=" ")   # sorted order
    print()
