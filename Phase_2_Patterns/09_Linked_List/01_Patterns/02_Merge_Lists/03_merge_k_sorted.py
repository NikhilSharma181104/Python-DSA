"""
Merge k Sorted Lists — Pattern File
LeetCode 23 — https://leetcode.com/problems/merge-k-sorted-lists/

Input:  [[1,4,5], [1,3,4], [2,6]]
Output: [1,1,2,3,4,4,5,6]

Two approaches:
1. Min-Heap       — O(n log k) time, O(k) space
2. Divide & Conquer — O(n log k) time, O(log k) space

This is the natural extension of "merge two sorted lists":
  merge(l1, l2) → merge(l1, l2, ..., lk)
"""

import heapq

# ============================================
# SETUP
# ============================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __lt__(self, other):
        """heapq comparison ke liye — ListNode directly heap mein push ho sake"""
        return self.val < other.val

def build_ll(arr):
    if not arr:
        return None
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head

def ll_to_list(head):
    result = []
    curr = head
    while curr:
        result.append(curr.val)
        curr = curr.next
    return result


# ============================================
# APPROACH 1: MIN-HEAP
# ============================================

def merge_k_heap(lists):
    """
    Idea:
    - Saari k lists ke heads ek min-heap mein daalo
    - Har step: smallest pop karo → result mein attach karo
    - Us node ka next heap mein push karo
    - Repeat until heap empty

    Why heap?
    - Har step mein k candidates mein se minimum chahiye
    - Heap gives min in O(log k) vs O(k) for linear scan

    Time: O(n log k) — n total nodes, each pushed/popped once
    Space: O(k) — heap holds at most k nodes at a time
    """
    heap = []
    for node in lists:
        if node:
            heapq.heappush(heap, node)

    dummy = ListNode(0)
    curr = dummy

    while heap:
        node = heapq.heappop(heap)    # smallest head
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, node.next)   # push next from same list

    return dummy.next


# ============================================
# APPROACH 2: DIVIDE & CONQUER
# ============================================

def merge_k_dc(lists):
    """
    Idea:
    - Pairwise merge karo — like merge sort bottom-up
    - Round 1: k/2 merges → k/2 lists
    - Round 2: k/4 merges → k/4 lists
    - ...until 1 list remains

    Example k=4:
      Round 1: merge(l0,l1), merge(l2,l3) → 2 lists
      Round 2: merge(result0, result1)     → 1 list

    Time: O(n log k) — log k rounds, each O(n) total work
    Space: O(log k) — recursion depth (if recursive merge used)
    """
    if not lists:
        return None
    while len(lists) > 1:
        merged = []
        for i in range(0, len(lists), 2):
            l1 = lists[i]
            l2 = lists[i + 1] if i + 1 < len(lists) else None
            merged.append(_merge_two(l1, l2))
        lists = merged
    return lists[0]


def _merge_two(l1, l2):
    """Merge two sorted lists — O(n + m), O(1) space"""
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
# TRACE: Why D&C is better than naive merge
# ============================================

"""
Naive: merge one by one
  merge(l1, l2)       → result1  (n1 + n2 work)
  merge(result1, l3)  → result2  (n1 + n2 + n3 work)
  ...
  Total: O(n * k)  ← bad for large k

D&C: pairwise merge
  Each node is merged O(log k) times (log k rounds)
  Total: O(n log k)  ← much better
"""


# ============================================
# TESTS
# ============================================

print("--- Merge k Sorted (Min-Heap) ---")

lists = [build_ll([1, 4, 5]), build_ll([1, 3, 4]), build_ll([2, 6])]
print("[[1,4,5],[1,3,4],[2,6]] →", ll_to_list(merge_k_heap(lists)))
# [1,1,2,3,4,4,5,6]

lists = [build_ll([]), build_ll([])]
print("[[], []] →", ll_to_list(merge_k_heap(lists)))
# []

lists = [build_ll([1])]
print("[[1]] →", ll_to_list(merge_k_heap(lists)))
# [1]

lists = [build_ll([1, 2, 3]), build_ll([4, 5, 6]), build_ll([7, 8, 9])]
print("[[1,2,3],[4,5,6],[7,8,9]] →", ll_to_list(merge_k_heap(lists)))
# [1,2,3,4,5,6,7,8,9]

print("\n--- Merge k Sorted (Divide & Conquer) ---")

lists = [build_ll([1, 4, 5]), build_ll([1, 3, 4]), build_ll([2, 6])]
print("[[1,4,5],[1,3,4],[2,6]] →", ll_to_list(merge_k_dc(lists)))
# [1,1,2,3,4,4,5,6]

lists = [build_ll([5]), build_ll([3]), build_ll([1]), build_ll([4]), build_ll([2])]
print("[[5],[3],[1],[4],[2]] →", ll_to_list(merge_k_dc(lists)))
# [1,2,3,4,5]


# ============================================
# COMPARISON
# ============================================

print("\n--- Comparison ---")

"""
Approach        | Time       | Space    | Notes
----------------|------------|----------|---------------------------
Naive (one by one)| O(n*k)   | O(1)     | Simple but slow for large k
Min-Heap        | O(n log k) | O(k)     | Best for streaming/online
Divide & Conquer| O(n log k) | O(log k) | Best overall, no extra heap

Both heap and D&C are O(n log k) — prefer D&C for lower space.
Use heap when lists arrive one at a time (streaming scenario).
"""

print("Heap:  O(n log k) time, O(k) space")
print("D&C:   O(n log k) time, O(log k) space — preferred")
