"""
Merge k Sorted Lists
LeetCode 23 — https://leetcode.com/problems/merge-k-sorted-lists/

Input:  [[1,4,5], [1,3,4], [2,6]]
Output: [1,1,2,3,4,4,5,6]

Two approaches:
1. Min-Heap — O(n log k)
2. Divide and Conquer (merge pairs) — O(n log k)
"""

import heapq

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __lt__(self, other):
        return self.val < other.val   # heapq comparison ke liye

def build_ll(arr):
    if not arr: return None
    head = ListNode(arr[0])
    curr = head
    for v in arr[1:]:
        curr.next = ListNode(v)
        curr = curr.next
    return head

def ll_to_list(head):
    res = []
    while head:
        res.append(head.val)
        head = head.next
    return res


# ============================================
# APPROACH 1: MIN-HEAP
# ============================================

def merge_k_lists_heap(lists):
    """
    Min-heap mein saari lists ke heads daalo.
    Har step mein smallest pop karo, result mein add karo.
    Us node ka next heap mein push karo.

    Time: O(n log k) — n total nodes, k lists
    Space: O(k) — heap size
    """
    heap = []
    for node in lists:
        if node:
            heapq.heappush(heap, node)

    dummy = ListNode(0)
    curr = dummy

    while heap:
        node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, node.next)

    return dummy.next


# ============================================
# APPROACH 2: DIVIDE AND CONQUER
# ============================================

def merge_k_lists_dc(lists):
    """
    Pairwise merge karo — like merge sort.
    Round 1: [0,1], [2,3], [4,5] merge
    Round 2: [01,23], [45] merge
    ...

    Time: O(n log k)
    Space: O(log k) — recursion
    """
    if not lists:
        return None
    while len(lists) > 1:
        merged = []
        for i in range(0, len(lists), 2):
            l1 = lists[i]
            l2 = lists[i + 1] if i + 1 < len(lists) else None
            merged.append(merge_two(l1, l2))
        lists = merged
    return lists[0]


def merge_two(l1, l2):
    dummy = ListNode(0)
    curr = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            curr.next = l1
            l1 = l1.next
        else:
            curr.next = l2
            l2 = l2.next
        curr = curr.next
    curr.next = l1 or l2
    return dummy.next


# ============================================
# TESTS
# ============================================

print("--- Merge k Sorted Lists (Heap) ---")
lists = [build_ll([1, 4, 5]), build_ll([1, 3, 4]), build_ll([2, 6])]
print(ll_to_list(merge_k_lists_heap(lists)))   # [1,1,2,3,4,4,5,6]

lists = [build_ll([]), build_ll([])]
print(ll_to_list(merge_k_lists_heap(lists)))   # []

lists = [build_ll([])]
print(ll_to_list(merge_k_lists_heap(lists)))   # []

print("\n--- Merge k Sorted Lists (Divide & Conquer) ---")
lists = [build_ll([1, 4, 5]), build_ll([1, 3, 4]), build_ll([2, 6])]
print(ll_to_list(merge_k_lists_dc(lists)))     # [1,1,2,3,4,4,5,6]
