"""
Reverse Nodes in k-Group
LeetCode 25 — https://leetcode.com/problems/reverse-nodes-in-k-group/

Input:  [1, 2, 3, 4, 5], k=2
Output: [2, 1, 4, 3, 5]

Input:  [1, 2, 3, 4, 5], k=3
Output: [3, 2, 1, 4, 5]

If remaining nodes < k, leave them as-is.

Approach:
1. Find kth node from current position
2. Reverse k nodes in-place
3. Reconnect with rest of list
4. Repeat

Time: O(n)
Space: O(1)
"""

# ============================================
# SETUP
# ============================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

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
# HELPER: Get kth node from curr
# ============================================

def get_kth(curr, k):
    """curr se k steps aage jao. Agar k nodes nahi hain to None return karo."""
    while curr and k > 0:
        curr = curr.next
        k -= 1
    return curr


# ============================================
# SOLUTION
# ============================================

def reverse_k_group(head, k):
    """
    dummy → [group1] → [group2] → ...

    Har iteration:
    1. kth = get_kth(group_prev, k)  → kth node of current group
    2. group_next = kth.next          → start of next group
    3. Reverse nodes from group_prev.next to kth
    4. Reconnect: group_prev → kth (new head), old_head → group_next
    5. Move group_prev to old_head (end of reversed group)

    Time: O(n)
    Space: O(1)
    """
    dummy = ListNode(0)
    dummy.next = head
    group_prev = dummy

    while True:
        kth = get_kth(group_prev, k)
        if not kth:
            break   # less than k nodes remaining — leave as-is

        group_next = kth.next

        # Reverse k nodes
        prev, curr = kth.next, group_prev.next
        while curr != group_next:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        # Reconnect
        old_head = group_prev.next   # will become tail of reversed group
        group_prev.next = kth        # kth is now the new head of reversed group
        old_head.next = group_next   # old head connects to next group
        group_prev = old_head        # advance group_prev

    return dummy.next


# ============================================
# TESTS
# ============================================

print("--- Reverse Nodes in k-Group ---")
print(ll_to_list(reverse_k_group(build_ll([1, 2, 3, 4, 5]), 2)))   # [2,1,4,3,5]
print(ll_to_list(reverse_k_group(build_ll([1, 2, 3, 4, 5]), 3)))   # [3,2,1,4,5]
print(ll_to_list(reverse_k_group(build_ll([1, 2, 3, 4, 5]), 1)))   # [1,2,3,4,5]
print(ll_to_list(reverse_k_group(build_ll([1, 2, 3, 4, 5]), 5)))   # [5,4,3,2,1]
print(ll_to_list(reverse_k_group(build_ll([1, 2]), 3)))             # [1,2]
print(ll_to_list(reverse_k_group(build_ll([1, 2, 3, 4, 5, 6]), 2)))# [2,1,4,3,6,5]
