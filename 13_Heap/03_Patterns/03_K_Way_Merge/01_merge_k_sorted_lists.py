# ============================================================
# Merge K Sorted Lists  (LeetCode 23 - Hard)
# ============================================================
# Merge k sorted linked lists into one sorted linked list.
#
# lists = [[1,4,5],[1,3,4],[2,6]]
# Output: [1,1,2,3,4,4,5,6]
#
# Heap stores (value, list_index, node) — always gives the
# current minimum across all k list heads in O(log k).
#
# Time:  O(n log k)  n=total nodes, k=number of lists
# Space: O(k)        heap size
# ============================================================

import heapq
from typing import Optional, List


class ListNode:
    def __init__(self, val=0, next=None):
        self.val  = val
        self.next = next

    def __lt__(self, other):   # needed for heap comparison
        return self.val < other.val


def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    dummy = ListNode(0)
    curr  = dummy
    heap  = []

    # Seed: push head of each non-empty list
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))

    while heap:
        val, i, node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next

        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))

    return dummy.next


# ----------------------------------------------------------
# Helper: build linked list from array / convert back
# ----------------------------------------------------------
def build_list(arr: List[int]) -> Optional[ListNode]:
    if not arr:
        return None
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head

def to_array(head: Optional[ListNode]) -> List[int]:
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    linked = [build_list(lst) for lst in lists]
    merged = merge_k_lists(linked)
    print(to_array(merged))   # [1, 1, 2, 3, 4, 4, 5, 6]
