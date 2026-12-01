"""
Swap Nodes in Pairs
LeetCode 24 — https://leetcode.com/problems/swap-nodes-in-pairs/

Swap every two adjacent nodes. Do not modify node values.

Input:  [1, 2, 3, 4]
Output: [2, 1, 4, 3]

Input:  []
Output: []

Input:  [1]
Output: [1]

Approach: Iterative with dummy node
- dummy → 1 → 2 → 3 → 4
- Swap 1 and 2: dummy → 2 → 1 → 3 → 4
- Move to next pair: swap 3 and 4

Time: O(n)
Space: O(1)
"""

# ============================================
# SETUP
# ============================================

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


# ============================================
# SOLUTION: Iterative
# ============================================

def swap_pairs(head):
    """
    dummy → first → second → rest
    After swap:
    dummy → second → first → rest

    Steps:
    1. second = first.next
    2. first.next = second.next  (first → rest)
    3. second.next = first       (second → first)
    4. prev.next = second        (prev → second)
    5. prev = first              (move prev to first, which is now second in pair)

    Time: O(n)
    Space: O(1)
    """
    dummy = ListNode(0)
    dummy.next = head
    prev = dummy

    while prev.next and prev.next.next:
        first  = prev.next
        second = prev.next.next

        # Swap
        first.next  = second.next
        second.next = first
        prev.next   = second

        # Move prev to end of swapped pair
        prev = first

    return dummy.next


# ============================================
# SOLUTION: Recursive
# ============================================

def swap_pairs_recursive(head):
    """
    Base case: 0 or 1 node
    Recursive: swap first two, then recurse on rest

    Time: O(n)
    Space: O(n) — call stack
    """
    if not head or not head.next:
        return head

    first  = head
    second = head.next

    first.next  = swap_pairs_recursive(second.next)
    second.next = first

    return second


# ============================================
# TESTS
# ============================================

print("--- Swap Nodes in Pairs (Iterative) ---")
print(ll_to_list(swap_pairs(build_ll([1, 2, 3, 4]))))   # [2,1,4,3]
print(ll_to_list(swap_pairs(build_ll([]))))              # []
print(ll_to_list(swap_pairs(build_ll([1]))))             # [1]
print(ll_to_list(swap_pairs(build_ll([1, 2, 3]))))       # [2,1,3]

print("\n--- Swap Nodes in Pairs (Recursive) ---")
print(ll_to_list(swap_pairs_recursive(build_ll([1, 2, 3, 4]))))   # [2,1,4,3]
print(ll_to_list(swap_pairs_recursive(build_ll([1, 2, 3]))))       # [2,1,3]
