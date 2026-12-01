"""
Floyd's Tortoise & Hare — Cycle Detection + Start
Named after Robert W. Floyd, 1967.

Two problems:
  LC 141: Linked List Cycle — does cycle exist?
  LC 142: Linked List Cycle II — where does cycle start?

Algorithm (2 phases):
  Phase 1: slow (1 step) + fast (2 steps) → meet inside cycle
  Phase 2: reset slow to head, both 1 step → meet at cycle start

Time: O(n), Space: O(1)
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_with_cycle(arr, pos):
    if not arr: return None
    nodes = [ListNode(v) for v in arr]
    for i in range(len(nodes)-1): nodes[i].next = nodes[i+1]
    if pos != -1: nodes[-1].next = nodes[pos]
    return nodes[0]

# ============================================
# PART 1: DETECT CYCLE (LC 141)
# ============================================

def has_cycle(head):
    """
    slow aur fast dono head se start.
    Cycle mein agar dono milte hain → cycle exists.
    fast None pe pahunche → no cycle.
    Time: O(n), Space: O(1)
    """
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False


# ============================================
# PART 2: FIND CYCLE START (LC 142)
# ============================================

def detect_cycle_start(head):
    """
    Phase 1: Detect cycle (slow/fast meet).
    Phase 2: Reset slow to head, both 1 step → cycle start.

    Math Proof:
      F = head to cycle start
      a = cycle start to meeting point
      C = cycle length
      fast = 2 * slow:
        F + a + nC = 2(F + a)
        F = nC - a
      → F steps from head = nC-a steps from meeting point
      → Both reach cycle start simultaneously.

    Time: O(n), Space: O(1)
    """
    slow = fast = head
    # Phase 1
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None   # no cycle

    # Phase 2
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next

    return slow

# ============================================
# TESTS
# ============================================

print("--- Floyd's Cycle Detection ---")
h = build_with_cycle([3,2,0,-4], 1)
print("Cycle exists:", has_cycle(h))          # True
node = detect_cycle_start(h)
print("Cycle starts at:", node.val)           # 2

h2 = build_with_cycle([1,2], 0)
print("Cycle [1,2] pos=0:", has_cycle(h2))    # True
node2 = detect_cycle_start(h2)
print("Cycle starts at:", node2.val)          # 1

h3 = build_with_cycle([1], -1)
print("No cycle [1]:", has_cycle(h3))         # False
print("Cycle start:", detect_cycle_start(h3)) # None
