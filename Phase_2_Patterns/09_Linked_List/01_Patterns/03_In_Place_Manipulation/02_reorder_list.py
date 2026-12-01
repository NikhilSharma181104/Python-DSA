"""
Reorder List
LeetCode 143 — https://leetcode.com/problems/reorder-list/

Input:  [1, 2, 3, 4, 5]
Output: [1, 5, 2, 4, 3]

Pattern: L0 → Ln → L1 → Ln-1 → L2 → Ln-2 → ...

Approach (3 steps):
1. Find middle (slow/fast pointer)
2. Reverse second half
3. Merge first half and reversed second half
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
# HELPERS
# ============================================

def find_middle(head):
    """Slow/fast pointer — middle node return karo"""
    slow, fast = head, head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    return slow   # slow = end of first half

def reverse(head):
    """Iterative reverse"""
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


# ============================================
# SOLUTION
# ============================================

def reorder_list(head):
    """
    Step 1: Find middle
      [1,2,3,4,5] → mid = node(3)

    Step 2: Reverse second half
      Second half: [4,5] → reversed: [5,4]

    Step 3: Merge alternately
      [1,2,3] + [5,4] → [1,5,2,4,3]

    Time: O(n)
    Space: O(1)
    """
    if not head or not head.next:
        return

    # Step 1: Find middle
    mid = find_middle(head)
    second = mid.next
    mid.next = None   # cut the list

    # Step 2: Reverse second half
    second = reverse(second)

    # Step 3: Merge alternately
    first = head
    while second:
        tmp1 = first.next
        tmp2 = second.next

        first.next = second
        second.next = tmp1

        first = tmp1
        second = tmp2


# ============================================
# TESTS
# ============================================

print("--- Reorder List ---")

head = build_ll([1, 2, 3, 4, 5])
reorder_list(head)
print("[1,2,3,4,5] →", ll_to_list(head))   # [1,5,2,4,3]

head = build_ll([1, 2, 3, 4])
reorder_list(head)
print("[1,2,3,4]   →", ll_to_list(head))   # [1,4,2,3]

head = build_ll([1])
reorder_list(head)
print("[1]         →", ll_to_list(head))   # [1]

head = build_ll([1, 2])
reorder_list(head)
print("[1,2]       →", ll_to_list(head))   # [1,2]


# ============================================
# TRACE
# ============================================

print("\n--- Trace [1,2,3,4,5] ---")
head = build_ll([1, 2, 3, 4, 5])

mid = find_middle(head)
print(f"Step 1: Middle = {mid.val}")

second = mid.next
mid.next = None
print(f"Step 1: First half = {ll_to_list(head)}")
print(f"Step 1: Second half = {ll_to_list(second)}")

second = reverse(second)
print(f"Step 2: Reversed second = {ll_to_list(second)}")

first = head
while second:
    tmp1 = first.next
    tmp2 = second.next
    first.next = second
    second.next = tmp1
    first = tmp1
    second = tmp2

print(f"Step 3: Merged = {ll_to_list(head)}")
