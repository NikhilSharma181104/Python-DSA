"""
Linked List Cycle II
LeetCode 142 — https://leetcode.com/problems/linked-list-cycle-ii/

Find the node where the cycle begins. Return null if no cycle.

Input:  [3,2,0,-4], pos=1
Output: Node at index 1 (value=2)

Input:  [1,2], pos=0
Output: Node at index 0 (value=1)

Input:  [1], pos=-1
Output: null

Approach: Floyd's Algorithm (Two Phase)
Phase 1: Detect cycle — slow/fast meet
Phase 2: Find entry — reset one pointer to head, move both 1 step

Math proof:
  F = distance from head to cycle start
  a = distance from cycle start to meeting point
  C = cycle length

  slow traveled: F + a
  fast traveled: F + a + n*C  (n extra loops)
  fast = 2 * slow:
    F + a + n*C = 2(F + a)
    n*C = F + a
    F = n*C - a

  → Moving F steps from head = moving (n*C - a) steps from meeting point
  → Both arrive at cycle start simultaneously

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

def build_ll_with_cycle(arr, pos):
    if not arr: return None
    nodes = [ListNode(v) for v in arr]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if pos != -1:
        nodes[-1].next = nodes[pos]
    return nodes[0]


# ============================================
# SOLUTION
# ============================================

def detect_cycle(head):
    """
    Phase 1: slow/fast se meeting point dhundo.
    Phase 2: slow ko head pe reset karo, dono 1 step chalao.
             Jahan milenge = cycle start.

    Time: O(n)
    Space: O(1)
    """
    slow = fast = head

    # Phase 1: Detect cycle
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None   # no cycle

    # Phase 2: Find cycle start
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next

    return slow


# ============================================
# TESTS
# ============================================

print("--- Linked List Cycle II ---")

head = build_ll_with_cycle([3, 2, 0, -4], 1)
node = detect_cycle(head)
print("Cycle start [3,2,0,-4] pos=1:", node.val)   # 2

head = build_ll_with_cycle([1, 2], 0)
node = detect_cycle(head)
print("Cycle start [1,2] pos=0:", node.val)         # 1

head = build_ll_with_cycle([1], -1)
node = detect_cycle(head)
print("No cycle [1]:", node)                        # None


# ============================================
# TRACE
# ============================================

print("\n--- Trace: [3,2,0,-4] pos=1 ---")
head = build_ll_with_cycle([3, 2, 0, -4], 1)
slow = fast = head

print("Phase 1: Find meeting point")
step = 0
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    step += 1
    print(f"  step {step}: slow={slow.val}, fast={fast.val}")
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
    print(f"  step {step}: slow={slow.val}, fast={fast.val}")
print(f"  → Cycle starts at node {slow.val}")
