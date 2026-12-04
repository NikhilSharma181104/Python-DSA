"""
Copy List with Random Pointer
LeetCode 138 — https://leetcode.com/problems/copy-list-with-random-pointer/

Each node has: val, next, random (points to any node or None).
Create a deep copy of the list.

Input:  [[7,null],[13,0],[11,4],[10,2],[1,0]]
Output: Deep copy with same structure

Approach 1: HashMap — original node → copy node
Approach 2: Interleaving — no extra space

Time: O(n)
Space: O(n) Approach 1, O(1) Approach 2
"""

# ============================================
# SETUP
# ============================================

class Node:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random


# ============================================
# APPROACH 1: HashMap
# ============================================

def copy_random_list_hashmap(head):
    """
    Pass 1: Har original node ka copy banao, map mein store karo.
    Pass 2: next aur random pointers set karo using map.

    Time: O(n)
    Space: O(n) — hashmap
    """
    if not head:
        return None

    # Pass 1: Create all copy nodes
    node_map = {}   # original → copy
    curr = head
    while curr:
        node_map[curr] = Node(curr.val)
        curr = curr.next

    # Pass 2: Set next and random
    curr = head
    while curr:
        if curr.next:
            node_map[curr].next = node_map[curr.next]
        if curr.random:
            node_map[curr].random = node_map[curr.random]
        curr = curr.next

    return node_map[head]


# ============================================
# APPROACH 2: Interleaving (O(1) space)
# ============================================

def copy_random_list_interleave(head):
    """
    Step 1: Har original node ke baad uska copy insert karo.
      1 → 1' → 2 → 2' → 3 → 3' → None

    Step 2: Copy nodes ke random pointers set karo.
      copy.random = original.random.next  (copy of random)

    Step 3: Lists separate karo.

    Time: O(n)
    Space: O(1) — no extra hashmap
    """
    if not head:
        return None

    # Step 1: Interleave copies
    curr = head
    while curr:
        copy = Node(curr.val)
        copy.next = curr.next
        curr.next = copy
        curr = copy.next

    # Step 2: Set random pointers
    curr = head
    while curr:
        if curr.random:
            curr.next.random = curr.random.next
        curr = curr.next.next

    # Step 3: Separate lists
    dummy = Node(0)
    copy_curr = dummy
    curr = head
    while curr:
        copy_curr.next = curr.next
        curr.next = curr.next.next
        copy_curr = copy_curr.next
        curr = curr.next

    return dummy.next


# ============================================
# HELPER: Build and verify
# ============================================

def build_list(data):
    """data = [(val, random_index or None), ...]"""
    if not data:
        return None
    nodes = [Node(val) for val, _ in data]
    for i, (_, rand_idx) in enumerate(data):
        if i < len(nodes) - 1:
            nodes[i].next = nodes[i + 1]
        if rand_idx is not None:
            nodes[i].random = nodes[rand_idx]
    return nodes[0]

def list_to_repr(head):
    result = []
    curr = head
    # First pass: index map
    index_map = {}
    tmp = head
    idx = 0
    while tmp:
        index_map[tmp] = idx
        tmp = tmp.next
        idx += 1
    # Second pass: build repr
    while curr:
        rand_idx = index_map[curr.random] if curr.random else None
        result.append((curr.val, rand_idx))
        curr = curr.next
    return result


# ============================================
# TESTS
# ============================================

print("--- Copy List with Random Pointer ---")

data = [(7, None), (13, 0), (11, 4), (10, 2), (1, 0)]
head = build_list(data)

copy1 = copy_random_list_hashmap(head)
print("HashMap approach:", list_to_repr(copy1))
# [(7, None), (13, 0), (11, 4), (10, 2), (1, 0)]

head = build_list(data)
copy2 = copy_random_list_interleave(head)
print("Interleave approach:", list_to_repr(copy2))
# [(7, None), (13, 0), (11, 4), (10, 2), (1, 0)]

# Verify deep copy (different objects)
print("Is deep copy (not same object):", copy1 is not head)   # True
