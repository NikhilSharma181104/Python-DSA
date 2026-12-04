"""
Reverse Linked List
LeetCode 206 — https://leetcode.com/problems/reverse-linked-list/

Input:  [1, 2, 3, 4, 5]
Output: [5, 4, 3, 2, 1]

Two approaches:
1. Iterative — O(n) time, O(1) space
2. Recursive — O(n) time, O(n) space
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

def ll_to_list(head):
    result = []
    curr = head
    while curr:
        result.append(curr.val)
        curr = curr.next
    return result


# ============================================
# APPROACH 1: ITERATIVE
# ============================================

def reverse_iterative(head):
    """
    prev/curr/next pointers se in-place reverse

    Visualization:
    prev=None  curr=1 → 2 → 3 → None
    Step 1: nxt=2, 1→None, prev=1, curr=2
    Step 2: nxt=3, 2→1, prev=2, curr=3
    Step 3: nxt=None, 3→2, prev=3, curr=None
    Return prev=3 (new head)

    Time: O(n)
    Space: O(1)
    """
    prev, curr = None, head
    while curr:
        nxt = curr.next    # save next
        curr.next = prev   # reverse pointer
        prev = curr        # advance prev
        curr = nxt         # advance curr
    return prev            # new head


# ============================================
# APPROACH 2: RECURSIVE
# ============================================

def reverse_recursive(head):
    """
    Base case: empty or single node
    Recursive case: reverse rest, then fix current pointer

    reverse([1,2,3,4,5]):
      → reverse([2,3,4,5]) returns 5 as new head
      → 2.next.next = 1  (i.e., 2→1 becomes 1←2)
      → 1.next = None
      → return 5

    Time: O(n)
    Space: O(n) — call stack
    """
    if not head or not head.next:
        return head
    new_head = reverse_recursive(head.next)
    head.next.next = head   # reverse the link
    head.next = None        # cut old forward link
    return new_head


# ============================================
# TESTS
# ============================================

print("--- Iterative Reverse ---")
head = build_ll([1, 2, 3, 4, 5])
new_head = reverse_iterative(head)
print("[1,2,3,4,5] →", ll_to_list(new_head))   # [5,4,3,2,1]

head = build_ll([1, 2])
new_head = reverse_iterative(head)
print("[1,2] →", ll_to_list(new_head))           # [2,1]

head = build_ll([1])
new_head = reverse_iterative(head)
print("[1] →", ll_to_list(new_head))             # [1]

print("\n--- Recursive Reverse ---")
head = build_ll([1, 2, 3, 4, 5])
new_head = reverse_recursive(head)
print("[1,2,3,4,5] →", ll_to_list(new_head))   # [5,4,3,2,1]

head = build_ll([1, 2])
new_head = reverse_recursive(head)
print("[1,2] →", ll_to_list(new_head))           # [2,1]


# ============================================
# TRACE (iterative)
# ============================================

print("\n--- Trace [1,2,3] ---")
head = build_ll([1, 2, 3])
prev, curr = None, head
step = 0
while curr:
    nxt = curr.next
    curr.next = prev
    print(f"  Step {step+1}: reversed {curr.val}.next → {prev.val if prev else 'None'}")
    prev = curr
    curr = nxt
    step += 1
print(f"  New head: {prev.val}")
