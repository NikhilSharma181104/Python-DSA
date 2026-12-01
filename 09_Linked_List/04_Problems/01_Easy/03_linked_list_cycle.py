"""
Linked List Cycle
LeetCode 141 — https://leetcode.com/problems/linked-list-cycle/

Input:  [3,2,0,-4], pos=1 (tail connects to index 1)
Output: True

Input:  [1,2], pos=-1
Output: False
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_ll_with_cycle(arr, pos):
    if not arr: return None
    nodes = [ListNode(v) for v in arr]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if pos != -1:
        nodes[-1].next = nodes[pos]
    return nodes[0]


def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False


print("--- Linked List Cycle ---")
print(has_cycle(build_ll_with_cycle([3, 2, 0, -4], 1)))   # True
print(has_cycle(build_ll_with_cycle([1, 2], 0)))           # True
print(has_cycle(build_ll_with_cycle([1], -1)))             # False
