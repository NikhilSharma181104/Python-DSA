"""
Merge Sort on Linked List
LeetCode 148 — https://leetcode.com/problems/sort-list/

Linked list ko O(n log n) time mein sort karo.
Why Merge Sort? Array pe Quick Sort best, but LL pe Merge Sort best:
  - LL ka middle dhundna: slow/fast pointer O(n)
  - Merge: O(n) in-place pointer rewiring (no extra array needed)
  - Quick Sort on LL: random access nahi → pivot selection hard

Input:  4 → 2 → 1 → 3
Output: 1 → 2 → 3 → 4

Time: O(n log n), Space: O(log n) recursion stack
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_ll(arr):
    if not arr: return None
    h = ListNode(arr[0]); c = h
    for v in arr[1:]: c.next = ListNode(v); c = c.next
    return h

def ll_to_list(head):
    r = []
    while head: r.append(head.val); head = head.next
    return r


def get_middle(head):
    """Slow/fast pointer — end of first half return karo."""
    slow, fast = head, head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    return slow

def merge(l1, l2):
    """Merge two sorted lists — O(n+m), O(1) space."""
    dummy = ListNode(0)
    curr = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            curr.next = l1; l1 = l1.next
        else:
            curr.next = l2; l2 = l2.next
        curr = curr.next
    curr.next = l1 or l2
    return dummy.next

def sort_list(head):
    """
    Merge Sort:
    1. Find middle (slow/fast)
    2. Split into two halves
    3. Recursively sort each half
    4. Merge sorted halves

    Time: O(n log n), Space: O(log n) call stack
    """
    if not head or not head.next:
        return head

    mid = get_middle(head)
    second = mid.next
    mid.next = None   # split

    left = sort_list(head)
    right = sort_list(second)
    return merge(left, right)


print("--- Merge Sort on Linked List ---")
h = build_ll([4, 2, 1, 3])
print("Input: ", ll_to_list(h))
h = sort_list(h)
print("Sorted:", ll_to_list(h))   # [1,2,3,4]

h2 = build_ll([-1, 5, 3, 4, 0])
print("\nInput: ", ll_to_list(h2))
h2 = sort_list(h2)
print("Sorted:", ll_to_list(h2))   # [-1,0,3,4,5]

h3 = build_ll([])
print("\nEmpty list:", ll_to_list(sort_list(h3)))   # []
