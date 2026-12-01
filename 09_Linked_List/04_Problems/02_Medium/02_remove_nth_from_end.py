"""
Remove Nth Node From End of List
LeetCode 19 — https://leetcode.com/problems/remove-nth-node-from-end-of-list/

Input:  [1, 2, 3, 4, 5], n=2
Output: [1, 2, 3, 5]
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


def remove_nth_from_end(head, n):
    dummy = ListNode(0)
    dummy.next = head
    slow = fast = dummy

    for _ in range(n + 1):
        fast = fast.next

    while fast:
        slow = slow.next
        fast = fast.next

    slow.next = slow.next.next
    return dummy.next


print("--- Remove Nth From End ---")
print(ll_to_list(remove_nth_from_end(build_ll([1, 2, 3, 4, 5]), 2)))   # [1,2,3,5]
print(ll_to_list(remove_nth_from_end(build_ll([1]), 1)))                # []
print(ll_to_list(remove_nth_from_end(build_ll([1, 2]), 1)))             # [1]
