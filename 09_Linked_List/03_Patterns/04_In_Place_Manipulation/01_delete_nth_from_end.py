"""
Remove Nth Node From End of List
LeetCode 19 — https://leetcode.com/problems/remove-nth-node-from-end-of-list/

Input:  [1, 2, 3, 4, 5], n=2
Output: [1, 2, 3, 5]

Approach: Two pointers with n-step gap
- fast ko n steps aage bhejo
- Phir slow aur fast saath chalao
- fast.next = None pe slow.next = target node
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
# SOLUTION
# ============================================

def remove_nth_from_end(head, n):
    """
    Dummy node use karo — head delete hone ka case handle hoga.
    fast ko n+1 steps aage bhejo (dummy se start karo).
    Phir slow aur fast saath chalao.
    slow.next = node to delete.

    Time: O(n) — single pass
    Space: O(1)
    """
    dummy = ListNode(0)
    dummy.next = head
    slow = fast = dummy

    # fast ko n+1 steps aage bhejo
    for _ in range(n + 1):
        fast = fast.next

    # Dono saath chalao
    while fast:
        slow = slow.next
        fast = fast.next

    # slow.next = nth from end — delete it
    slow.next = slow.next.next

    return dummy.next


# ============================================
# TESTS
# ============================================

print("--- Remove Nth From End ---")

head = build_ll([1, 2, 3, 4, 5])
print("[1,2,3,4,5] n=2 →", ll_to_list(remove_nth_from_end(head, 2)))   # [1,2,3,5]

head = build_ll([1])
print("[1] n=1 →", ll_to_list(remove_nth_from_end(head, 1)))            # []

head = build_ll([1, 2])
print("[1,2] n=1 →", ll_to_list(remove_nth_from_end(head, 1)))          # [1]

head = build_ll([1, 2])
print("[1,2] n=2 →", ll_to_list(remove_nth_from_end(head, 2)))          # [2] (delete head)

head = build_ll([1, 2, 3, 4, 5])
print("[1,2,3,4,5] n=5 →", ll_to_list(remove_nth_from_end(head, 5)))   # [2,3,4,5] (delete head)


# ============================================
# TRACE
# ============================================

print("\n--- Trace [1,2,3,4,5] n=2 ---")
head = build_ll([1, 2, 3, 4, 5])
dummy = ListNode(0)
dummy.next = head
slow = fast = dummy

print("Moving fast n+1=3 steps ahead:")
for i in range(3):
    fast = fast.next
    print(f"  fast step {i+1}: fast={fast.val}")

print("Moving both until fast=None:")
step = 0
while fast:
    slow = slow.next
    fast = fast.next
    step += 1
    print(f"  step {step}: slow={slow.val}, fast={'None' if not fast else fast.val}")

print(f"Delete slow.next = {slow.next.val}")
slow.next = slow.next.next
print("Result:", ll_to_list(dummy.next))
