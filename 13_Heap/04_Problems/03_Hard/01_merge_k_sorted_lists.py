# ============================================================
# Merge K Sorted Lists  (LeetCode 23 - Hard)
# ============================================================
# See 03_Patterns/03_K_Way_Merge/01_merge_k_sorted_lists.py for full explanation.
# ============================================================
import heapq
from typing import Optional, List


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val; self.next = next
    def __lt__(self, other): return self.val < other.val


def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    dummy = ListNode(0)
    curr = dummy
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    while heap:
        val, i, node = heapq.heappop(heap)
        curr.next = node; curr = curr.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next


def build(arr): 
    if not arr: return None
    h = ListNode(arr[0]); c = h
    for v in arr[1:]: c.next = ListNode(v); c = c.next
    return h

def to_arr(h):
    r = []
    while h: r.append(h.val); h = h.next
    return r


if __name__ == "__main__":
    lists = [[1,4,5],[1,3,4],[2,6]]
    print(to_arr(merge_k_lists([build(l) for l in lists])))
    # [1,1,2,3,4,4,5,6]
