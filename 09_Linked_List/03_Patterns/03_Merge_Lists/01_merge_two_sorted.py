"""
Merge Two Sorted Lists
LeetCode 21 — https://leetcode.com/problems/merge-two-sorted-lists/

Input:  l1=[1,2,4], l2=[1,3,4]
Output: [1,1,2,3,4,4]

Approach: Dummy node + two pointers
- Compare heads of both lists
- Attach smaller one to result
- Advance that list's pointer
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
# SOLUTION: Iterative
# ============================================

def merge_two_sorted(l1, l2):
    """
    Dummy node se result list banao.
    Dono lists se chote element ko attach karte jao.

    Time: O(n + m)
    Space: O(1) — no new nodes, just pointer rewiring
    """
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

    # Attach remaining nodes (one list may still have elements)
    curr.next = l1 if l1 else l2

    return dummy.next


# ============================================
# SOLUTION: Recursive
# ============================================

def merge_recursive(l1, l2):
    """
    Base cases: ek list empty ho to dusri return karo
    Recursive: chota head choose karo, baaki merge karo

    Time: O(n + m)
    Space: O(n + m) — call stack
    """
    if not l1:
        return l2
    if not l2:
        return l1
    if l1.val <= l2.val:
        l1.next = merge_recursive(l1.next, l2)
        return l1
    else:
        l2.next = merge_recursive(l1, l2.next)
        return l2


# ============================================
# TESTS
# ============================================

print("--- Merge Two Sorted (Iterative) ---")

l1 = build_ll([1, 2, 4])
l2 = build_ll([1, 3, 4])
print("[1,2,4] + [1,3,4] →", ll_to_list(merge_two_sorted(l1, l2)))   # [1,1,2,3,4,4]

l1 = build_ll([])
l2 = build_ll([0])
print("[] + [0] →", ll_to_list(merge_two_sorted(l1, l2)))             # [0]

l1 = build_ll([])
l2 = build_ll([])
print("[] + [] →", ll_to_list(merge_two_sorted(l1, l2)))              # []

l1 = build_ll([1, 3, 5, 7])
l2 = build_ll([2, 4, 6, 8])
print("[1,3,5,7] + [2,4,6,8] →", ll_to_list(merge_two_sorted(l1, l2)))  # [1,2,3,4,5,6,7,8]

print("\n--- Merge Two Sorted (Recursive) ---")

l1 = build_ll([1, 2, 4])
l2 = build_ll([1, 3, 4])
print("[1,2,4] + [1,3,4] →", ll_to_list(merge_recursive(l1, l2)))    # [1,1,2,3,4,4]
