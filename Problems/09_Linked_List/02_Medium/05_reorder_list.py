"""
Reorder List
LeetCode 143 — https://leetcode.com/problems/reorder-list/

Input:  [1, 2, 3, 4, 5]
Output: [1, 5, 2, 4, 3]

Steps: Find middle → Reverse second half → Merge alternately
"""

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


def reorder_list(head):
    if not head or not head.next:
        return

    # Step 1: Find middle
    slow, fast = head, head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # Step 2: Reverse second half
    second = slow.next
    slow.next = None
    prev, curr = None, second
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    second = prev

    # Step 3: Merge alternately
    first = head
    while second:
        tmp1, tmp2 = first.next, second.next
        first.next = second
        second.next = tmp1
        first = tmp1
        second = tmp2


print("--- Reorder List ---")
h = build_ll([1, 2, 3, 4, 5])
reorder_list(h)
print(ll_to_list(h))   # [1,5,2,4,3]

h = build_ll([1, 2, 3, 4])
reorder_list(h)
print(ll_to_list(h))   # [1,4,2,3]
