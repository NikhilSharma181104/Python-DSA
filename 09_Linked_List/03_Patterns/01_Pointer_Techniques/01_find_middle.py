"""
Find Middle of Linked List
LeetCode 876 — https://leetcode.com/problems/middle-of-the-linked-list/

Input:  [1, 2, 3, 4, 5]
Output: Node with value 3

Input:  [1, 2, 3, 4, 5, 6]
Output: Node with value 4  (second middle for even length)

Approach: Slow/Fast pointer
- fast 2x speed se chalta hai
- fast None pe pahunche to slow middle pe hoga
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


# ============================================
# SOLUTION
# ============================================

def find_middle(head):
    """
    Slow/Fast pointer:
    - slow: 1 step
    - fast: 2 steps
    - When fast reaches end, slow is at middle

    Time: O(n)
    Space: O(1)
    """
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


# ============================================
# TESTS
# ============================================

print("--- Find Middle ---")

# Odd length
head = build_ll([1, 2, 3, 4, 5])
mid = find_middle(head)
print("Odd  [1,2,3,4,5]   → middle:", mid.val)   # 3

# Even length
head = build_ll([1, 2, 3, 4, 5, 6])
mid = find_middle(head)
print("Even [1,2,3,4,5,6] → middle:", mid.val)   # 4 (second middle)

# Single node
head = build_ll([42])
mid = find_middle(head)
print("Single [42]        → middle:", mid.val)   # 42

# Two nodes
head = build_ll([1, 2])
mid = find_middle(head)
print("Two  [1,2]         → middle:", mid.val)   # 2


# ============================================
# TRACE (odd length)
# ============================================

print("\n--- Trace [1,2,3,4,5] ---")
head = build_ll([1, 2, 3, 4, 5])
slow = fast = head
step = 0
while fast and fast.next:
    print(f"  Step {step}: slow={slow.val}, fast={fast.val}")
    slow = slow.next
    fast = fast.next.next
    step += 1
print(f"  Step {step}: slow={slow.val}, fast={'None' if not fast else fast.val}")
print(f"  Middle = {slow.val}")
