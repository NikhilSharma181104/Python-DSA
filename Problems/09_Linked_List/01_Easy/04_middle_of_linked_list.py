"""
Middle of the Linked List
LeetCode 876 — https://leetcode.com/problems/middle-of-the-linked-list/

Input:  [1, 2, 3, 4, 5]
Output: [3, 4, 5]  (node with value 3)

Input:  [1, 2, 3, 4, 5, 6]
Output: [4, 5, 6]  (second middle)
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


def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


print("--- Middle of Linked List ---")
print(ll_to_list(middle_node(build_ll([1, 2, 3, 4, 5]))))     # [3,4,5]
print(ll_to_list(middle_node(build_ll([1, 2, 3, 4, 5, 6]))))  # [4,5,6]
print(ll_to_list(middle_node(build_ll([1]))))                  # [1]
