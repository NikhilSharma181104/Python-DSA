"""
Merge Two Sorted Lists
LeetCode 21 — https://leetcode.com/problems/merge-two-sorted-lists/

Input:  l1=[1,2,4], l2=[1,3,4]
Output: [1,1,2,3,4,4]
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


def merge_two_lists(l1, l2):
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


print("--- Merge Two Sorted Lists ---")
print(ll_to_list(merge_two_lists(build_ll([1, 2, 4]), build_ll([1, 3, 4]))))   # [1,1,2,3,4,4]
print(ll_to_list(merge_two_lists(build_ll([]), build_ll([]))))                  # []
print(ll_to_list(merge_two_lists(build_ll([]), build_ll([0]))))                 # [0]
