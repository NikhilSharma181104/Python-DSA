"""
Find Cycle Start in Linked List
LeetCode 142 — https://leetcode.com/problems/linked-list-cycle-ii/

Input:  [3, 2, 0, -4], tail connects to index 1
Output: Node at index 1 (value = 2)

Approach: Floyd's + Math
Step 1: Detect cycle (slow/fast meet)
Step 2: Reset one pointer to head
Step 3: Move both 1 step at a time → they meet at cycle start
"""

# ============================================
# SETUP
# ============================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_ll_with_cycle(arr, cycle_pos):
    if not arr:
        return None
    nodes = [ListNode(v) for v in arr]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if cycle_pos != -1:
        nodes[-1].next = nodes[cycle_pos]
    return nodes[0]


# ============================================
# SOLUTION
# ============================================

def detect_cycle_start(head):
    """
    Step 1: Floyd's — slow/fast meet karo
    Step 2: slow ko head pe reset karo
    Step 3: slow aur fast dono 1 step chalao
            → jahan milenge = cycle start

    Math:
      F = head to cycle start
      a = cycle start to meeting point
      C = cycle length

      F = n*C - a  (from Floyd's proof)
      → head se F steps = cycle start se (n*C - a) steps
      → dono same node pe milenge = cycle start

    Time: O(n)
    Space: O(1)
    """
    slow = fast = head

    # Step 1: Detect cycle
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None   # no cycle

    # Step 2: Reset slow to head
    slow = head

    # Step 3: Move both 1 step — meet at cycle start
    while slow != fast:
        slow = slow.next
        fast = fast.next

    return slow   # cycle start node


# ============================================
# TESTS
# ============================================

print("--- Find Cycle Start ---")

# Cycle at index 1 (value = 2)
head = build_ll_with_cycle([3, 2, 0, -4], 1)
node = detect_cycle_start(head)
print("Cycle start [3,2,0,-4] pos=1:", node.val)   # 2

# Cycle at index 0 (value = 1)
head = build_ll_with_cycle([1, 2], 0)
node = detect_cycle_start(head)
print("Cycle start [1,2] pos=0:", node.val)         # 1

# No cycle
from types import SimpleNamespace
class ListNodeNoCycle:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_ll(arr):
    if not arr:
        return None
    head = ListNodeNoCycle(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNodeNoCycle(val)
        curr = curr.next
    return head

head = build_ll([1, 2, 3])
node = detect_cycle_start(head)
print("No cycle [1,2,3]:", node)   # None


# ============================================
# TRACE
# ============================================

print("\n--- Trace [3,2,0,-4] cycle at pos 1 ---")
head = build_ll_with_cycle([3, 2, 0, -4], 1)
slow = fast = head

print("Phase 1: Find meeting point")
step = 0
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    step += 1
    print(f"  Step {step}: slow={slow.val}, fast={fast.val}")
    if slow == fast:
        print(f"  → Met at node {slow.val}")
        break

print("Phase 2: Find cycle start")
slow = head
step = 0
while slow != fast:
    slow = slow.next
    fast = fast.next
    step += 1
    print(f"  Step {step}: slow={slow.val}, fast={fast.val}")
print(f"  → Cycle starts at node {slow.val}")
