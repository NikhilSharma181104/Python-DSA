"""
Sort List
LeetCode 148 — https://leetcode.com/problems/sort-list/

Input:  [4, 2, 1, 3]
Output: [1, 2, 3, 4]

Approach: Merge Sort on Linked List
1. Split list in half (slow/fast pointer)
2. Recursively sort each half
3. Merge two sorted halves

Time: O(n log n)
Space: O(log n) — recursion stack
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


def sort_list(head):
    """
    Merge sort on linked list.

    Time: O(n log n)
    Space: O(log n) — call stack
    """
    # Base case: 0 or 1 node
    if not head or not head.next:
        return head

    # Step 1: Find middle and split
    mid = get_middle(head)
    second = mid.next
    mid.next = None   # cut

    # Step 2: Recursively sort
    left = sort_list(head)
    right = sort_list(second)

    # Step 3: Merge
    return merge(left, right)


def get_middle(head):
    """Slow/fast pointer — end of first half return karo"""
    slow, fast = head, head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def merge(l1, l2):
    """Merge two sorted lists"""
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


print("--- Sort List ---")
print(ll_to_list(sort_list(build_ll([4, 2, 1, 3]))))         # [1,2,3,4]
print(ll_to_list(sort_list(build_ll([-1, 5, 3, 4, 0]))))     # [-1,0,3,4,5]
print(ll_to_list(sort_list(build_ll([1]))))                   # [1]
print(ll_to_list(sort_list(build_ll([]))))                    # []
