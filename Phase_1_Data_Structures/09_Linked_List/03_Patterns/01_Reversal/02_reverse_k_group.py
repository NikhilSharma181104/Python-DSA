"""
Reverse Nodes in k-Group
LeetCode 25 — https://leetcode.com/problems/reverse-nodes-in-k-group/

Input:  [1, 2, 3, 4, 5], k=2
Output: [2, 1, 4, 3, 5]

Input:  [1, 2, 3, 4, 5], k=3
Output: [3, 2, 1, 4, 5]

Approach:
1. Check if k nodes available
2. Reverse k nodes
3. Connect reversed group to rest
4. Recurse/iterate for next group
"""

# ============================================
# SETUP
# ============================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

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
# HELPER: Reverse k nodes starting from head
# ============================================

def reverse_k_nodes(head, k):
    """
    k nodes reverse karo, return (new_head, old_head)
    old_head = next group ka starting point
    """
    prev, curr = None, head
    for _ in range(k):
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev, curr   # new_head, remaining list start


# ============================================
# SOLUTION: Iterative
# ============================================

def reverse_k_group(head, k):
    """
    Time: O(n)
    Space: O(1)
    """
    dummy = ListNode(0)
    dummy.next = head
    group_prev = dummy

    while True:
        # Check if k nodes available
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if not kth:
                return dummy.next   # less than k nodes left, stop

        group_next = kth.next   # node after this group

        # Reverse k nodes
        new_head, _ = reverse_k_nodes(group_prev.next, k)

        # Connect: group_prev → new_head, old_head → group_next
        old_head = group_prev.next
        group_prev.next = new_head
        old_head.next = group_next

        # Move group_prev to end of reversed group (= old_head)
        group_prev = old_head


# ============================================
# TESTS
# ============================================

print("--- Reverse k-Group ---")

head = build_ll([1, 2, 3, 4, 5])
print("[1,2,3,4,5] k=2 →", ll_to_list(reverse_k_group(head, 2)))   # [2,1,4,3,5]

head = build_ll([1, 2, 3, 4, 5])
print("[1,2,3,4,5] k=3 →", ll_to_list(reverse_k_group(head, 3)))   # [3,2,1,4,5]

head = build_ll([1, 2, 3, 4, 5])
print("[1,2,3,4,5] k=1 →", ll_to_list(reverse_k_group(head, 1)))   # [1,2,3,4,5]

head = build_ll([1, 2, 3, 4, 5])
print("[1,2,3,4,5] k=5 →", ll_to_list(reverse_k_group(head, 5)))   # [5,4,3,2,1]

head = build_ll([1, 2])
print("[1,2] k=3 →", ll_to_list(reverse_k_group(head, 3)))          # [1,2] (less than k)
