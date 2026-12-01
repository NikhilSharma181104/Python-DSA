"""
Palindrome Linked List
LeetCode 234 — https://leetcode.com/problems/palindrome-linked-list/

Input:  [1, 2, 2, 1]
Output: True

Input:  [1, 2]
Output: False

Approach:
1. Find middle (slow/fast)
2. Reverse second half
3. Compare first and second half
4. (Optional) Restore list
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


def is_palindrome(head):
    if not head or not head.next:
        return True

    # Step 1: Find middle
    slow, fast = head, head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    # Step 2: Reverse second half
    prev, curr = None, slow
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    second = prev   # head of reversed second half

    # Step 3: Compare
    first = head
    while second:
        if first.val != second.val:
            return False
        first = first.next
        second = second.next

    return True


print("--- Palindrome Linked List ---")
print(is_palindrome(build_ll([1, 2, 2, 1])))      # True
print(is_palindrome(build_ll([1, 2])))             # False
print(is_palindrome(build_ll([1])))                # True
print(is_palindrome(build_ll([1, 2, 3, 2, 1])))   # True
print(is_palindrome(build_ll([1, 2, 3, 4, 5])))   # False
