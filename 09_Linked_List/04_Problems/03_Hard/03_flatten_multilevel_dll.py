"""
Flatten a Multilevel Doubly Linked List
LeetCode 430 — https://leetcode.com/problems/flatten-a-multilevel-doubly-linked-list/

Each node has: val, prev, next, child.
Child points to a separate doubly linked list (sub-list).
Flatten so all nodes appear in a single-level DLL.

Input:
1 - 2 - 3 - 4 - 5 - 6
        |
        7 - 8 - 9 - 10
            |
            11 - 12

Output: 1 - 2 - 3 - 7 - 8 - 11 - 12 - 9 - 10 - 4 - 5 - 6

Approach: DFS / Stack
- Jab child mile → child list ko current position pe insert karo
- Phir continue karo

Time: O(n)
Space: O(n) — stack / recursion
"""

# ============================================
# SETUP
# ============================================

class Node:
    def __init__(self, val=0, prev=None, next=None, child=None):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child


# ============================================
# SOLUTION: Iterative (Stack)
# ============================================

def flatten(head):
    """
    Stack use karo:
    - Jab child mile → next ko stack mein push karo
    - child ko current node ka next banao
    - Stack se pop karo jab next None ho

    Time: O(n)
    Space: O(n) — stack
    """
    if not head:
        return head

    stack = []
    curr = head

    while curr:
        if curr.child:
            # Push next onto stack (if exists)
            if curr.next:
                stack.append(curr.next)

            # Connect child as next
            curr.next = curr.child
            curr.child.prev = curr
            curr.child = None   # clear child pointer

        # If no next but stack has nodes
        if not curr.next and stack:
            nxt = stack.pop()
            curr.next = nxt
            nxt.prev = curr

        curr = curr.next

    return head


# ============================================
# SOLUTION: Recursive (DFS)
# ============================================

def flatten_recursive(head):
    """
    Har node pe: agar child hai to child list flatten karo,
    tail dhundo, aur next se connect karo.

    Time: O(n)
    Space: O(depth) — recursion stack
    """
    curr = head
    while curr:
        if curr.child:
            child_head = curr.child
            child_tail = flatten_recursive(child_head)

            # Insert child list between curr and curr.next
            next_node = curr.next
            curr.next = child_head
            child_head.prev = curr
            child_tail.next = next_node
            if next_node:
                next_node.prev = child_tail
            curr.child = None

        curr = curr.next

    # Return tail of this level
    node = head
    while node and node.next:
        node = node.next
    return node


# ============================================
# HELPERS
# ============================================

def build_multilevel():
    """Build the example from the problem"""
    nodes = [Node(i) for i in range(1, 13)]
    # Level 1: 1-2-3-4-5-6
    for i in range(5):
        nodes[i].next = nodes[i + 1]
        nodes[i + 1].prev = nodes[i]
    # Level 2: 7-8-9-10 (child of 3)
    nodes[2].child = nodes[6]
    for i in range(6, 9):
        nodes[i].next = nodes[i + 1]
        nodes[i + 1].prev = nodes[i]
    # Level 3: 11-12 (child of 8)
    nodes[7].child = nodes[10]
    nodes[10].next = nodes[11]
    nodes[11].prev = nodes[10]
    return nodes[0]

def ll_to_list(head):
    res = []
    while head:
        res.append(head.val)
        head = head.next
    return res


# ============================================
# TESTS
# ============================================

print("--- Flatten Multilevel DLL ---")

head = build_multilevel()
result = flatten(head)
print("Iterative:", ll_to_list(result))
# [1, 2, 3, 7, 8, 11, 12, 9, 10, 4, 5, 6]

head2 = build_multilevel()
result2 = flatten_recursive(head2)
print("Recursive:", ll_to_list(result2))
# [1, 2, 3, 7, 8, 11, 12, 9, 10, 4, 5, 6]

# Verify prev pointers
print("\nVerify prev pointers (should all be True):")
curr = result
while curr and curr.next:
    assert curr.next.prev == curr, f"prev pointer broken at {curr.val}"
    curr = curr.next
print("All prev pointers correct!")
