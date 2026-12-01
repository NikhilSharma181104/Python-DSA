"""
Reverse Linked List
LeetCode 206 — https://leetcode.com/problems/reverse-linked-list/

Input:  [1, 2, 3, 4, 5]
Output: [5, 4, 3, 2, 1]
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


def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


print("--- Reverse Linked List ---")
print(ll_to_list(reverse_list(build_ll([1, 2, 3, 4, 5]))))   # [5,4,3,2,1]
print(ll_to_list(reverse_list(build_ll([1, 2]))))             # [2,1]
print(ll_to_list(reverse_list(build_ll([]))))                 # []
