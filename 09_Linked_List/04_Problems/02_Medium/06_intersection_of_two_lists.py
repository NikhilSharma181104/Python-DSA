"""
Intersection of Two Linked Lists
LeetCode 160 — https://leetcode.com/problems/intersection-of-two-linked-lists/

Find the node where two linked lists intersect.
Return null if no intersection.

listA = [4,1,8,4,5]
listB = [5,6,1,8,4,5]
Output: Node with value 8

Approach: Two Pointers (length equalization)
- pA starts at headA, pB starts at headB
- When pA reaches end → redirect to headB
- When pB reaches end → redirect to headA
- They will meet at intersection (or both reach None = no intersection)

Why it works:
  pA travels: lenA + lenB
  pB travels: lenB + lenA
  → same total distance → meet at intersection

Time: O(n + m)
Space: O(1)
"""

# ============================================
# SETUP
# ============================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_intersecting_lists(listA_vals, listB_vals, shared_vals):
    """Build two lists that share a common tail"""
    # Build shared tail
    shared_head = None
    if shared_vals:
        shared_head = ListNode(shared_vals[0])
        curr = shared_head
        for v in shared_vals[1:]:
            curr.next = ListNode(v)
            curr = curr.next

    # Build listA
    headA = None
    if listA_vals:
        headA = ListNode(listA_vals[0])
        curr = headA
        for v in listA_vals[1:]:
            curr.next = ListNode(v)
            curr = curr.next
        if shared_head:
            curr.next = shared_head
    else:
        headA = shared_head

    # Build listB
    headB = None
    if listB_vals:
        headB = ListNode(listB_vals[0])
        curr = headB
        for v in listB_vals[1:]:
            curr.next = ListNode(v)
            curr = curr.next
        if shared_head:
            curr.next = shared_head
    else:
        headB = shared_head

    return headA, headB, shared_head


# ============================================
# SOLUTION
# ============================================

def get_intersection_node(headA, headB):
    """
    Two pointers:
    - pA aur pB dono simultaneously chalte hain
    - End pe dusri list ke head pe redirect hote hain
    - Equal total distance ke baad milte hain

    Time: O(n + m)
    Space: O(1)
    """
    if not headA or not headB:
        return None

    pA, pB = headA, headB

    while pA != pB:
        pA = pA.next if pA else headB
        pB = pB.next if pB else headA

    return pA   # intersection node (or None if no intersection)


# ============================================
# TESTS
# ============================================

print("--- Intersection of Two Linked Lists ---")

# Test 1: Intersection at node 8
headA, headB, shared = build_intersecting_lists([4, 1], [5, 6, 1], [8, 4, 5])
result = get_intersection_node(headA, headB)
print("Intersection:", result.val if result else None)   # 8

# Test 2: No intersection
headA, headB, _ = build_intersecting_lists([2, 6, 4], [1, 5], [])
result = get_intersection_node(headA, headB)
print("No intersection:", result)   # None

# Test 3: Same list (entire overlap)
headA, headB, shared = build_intersecting_lists([], [], [1, 2, 3])
result = get_intersection_node(headA, headB)
print("Full overlap:", result.val if result else None)   # 1


# ============================================
# TRACE
# ============================================

print("\n--- Trace ---")
headA, headB, shared = build_intersecting_lists([4, 1], [5, 6, 1], [8, 4, 5])
pA, pB = headA, headB
step = 0
while pA != pB:
    print(f"  step {step}: pA={pA.val if pA else 'None'}, pB={pB.val if pB else 'None'}")
    pA = pA.next if pA else headB
    pB = pB.next if pB else headA
    step += 1
print(f"  step {step}: pA={pA.val if pA else 'None'}, pB={pB.val if pB else 'None'} → MEET")
