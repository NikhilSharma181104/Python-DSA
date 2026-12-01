"""
Detect Cycle in Linked List
LeetCode 141 — https://leetcode.com/problems/linked-list-cycle/

Input:  [3, 2, 0, -4], tail connects to index 1
Output: True

Input:  [1, 2], no cycle
Output: False

Approach: Floyd's Cycle Detection (Tortoise and Hare)
- slow: 1 step, fast: 2 steps
- Agar cycle hai → slow aur fast kabhi milenge
- Agar cycle nahi → fast None pe pahunch jayega
"""

# ============================================
# SETUP
# ============================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_ll_with_cycle(arr, cycle_pos):
    """
    cycle_pos: index jahan tail connect hoga (-1 = no cycle)
    """
    if not arr:
        return None
    nodes = [ListNode(v) for v in arr]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if cycle_pos != -1:
        nodes[-1].next = nodes[cycle_pos]   # create cycle
    return nodes[0]

def build_ll(arr):
    return build_ll_with_cycle(arr, -1)


# ============================================
# SOLUTION
# ============================================

def has_cycle(head):
    """
    Floyd's algorithm:
    - slow aur fast dono head se start
    - slow 1 step, fast 2 steps
    - Agar cycle hai: fast eventually slow ko pakad lega
    - Agar no cycle: fast None pe pahunch jayega

    Time: O(n)
    Space: O(1)
    """
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False


# ============================================
# TESTS
# ============================================

print("--- Detect Cycle ---")

# Cycle at index 1
head = build_ll_with_cycle([3, 2, 0, -4], 1)
print("Cycle at pos 1:", has_cycle(head))   # True

# Cycle at index 0 (self loop)
head = build_ll_with_cycle([1, 2], 0)
print("Cycle at pos 0:", has_cycle(head))   # True

# No cycle
head = build_ll([1])
print("No cycle [1]:", has_cycle(head))     # False

head = build_ll([1, 2, 3, 4, 5])
print("No cycle [1..5]:", has_cycle(head))  # False


# ============================================
# WHY DOES FLOYD'S WORK?
# ============================================

print("\n--- Why Floyd's Works ---")

"""
Cycle mein:
- slow aur fast dono cycle mein enter karte hain
- fast, slow se 2x speed pe hai
- Relative speed = 1 step per iteration
- Ek circular track pe agar ek runner 2x fast ho,
  to wo slower runner ko zaroor pakad lega

Mathematical proof:
  Let:
    F = distance from head to cycle start
    C = cycle length
    a = distance from cycle start to meeting point

  slow ne chale: F + a steps
  fast ne chale: F + a + n*C steps (n full loops extra)

  fast = 2 * slow:
    F + a + n*C = 2(F + a)
    n*C = F + a
    F = n*C - a

  → Iska use cycle start dhundne mein hota hai (LC 142)
"""

print("Floyd's: O(n) time, O(1) space — optimal cycle detection")
