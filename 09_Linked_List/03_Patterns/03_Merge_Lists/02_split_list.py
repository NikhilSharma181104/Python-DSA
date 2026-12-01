"""
Split Linked List
Two variants:
1. Split into two equal halves (used in merge sort)
2. Split into k parts (LC 725)

Input (halves): [1, 2, 3, 4, 5]
Output: [1,2,3] and [4,5]

Input (k parts): [1,2,3,4,5], k=3
Output: [[1,2], [3,4], [5]]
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
# SPLIT INTO TWO HALVES
# ============================================

def split_in_half(head):
    """
    Slow/fast pointer se middle dhundo.
    Middle ke baad ka link cut karo.

    Odd  [1,2,3,4,5] → [1,2,3] and [4,5]
    Even [1,2,3,4]   → [1,2]   and [3,4]

    Time: O(n)
    Space: O(1)
    """
    if not head or not head.next:
        return head, None

    slow, fast = head, head
    prev = None

    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next

    # Cut the link
    prev.next = None

    return head, slow   # first half, second half


# ============================================
# SPLIT INTO K PARTS (LC 725)
# ============================================

def split_list_to_parts(head, k):
    """
    n nodes ko k parts mein split karo.
    Pehle (n % k) parts mein ek extra node hoga.

    Example: n=5, k=3
      base_size = 5 // 3 = 1
      extra = 5 % 3 = 2
      Parts: [1,2], [3,4], [5]  (first 2 parts have 1 extra)

    Time: O(n)
    Space: O(k) — result array
    """
    # Count total nodes
    n = 0
    curr = head
    while curr:
        n += 1
        curr = curr.next

    base_size = n // k
    extra = n % k   # first 'extra' parts have one more node

    result = []
    curr = head

    for i in range(k):
        part_head = curr
        part_size = base_size + (1 if i < extra else 0)

        # Traverse part_size - 1 steps
        for _ in range(part_size - 1):
            if curr:
                curr = curr.next

        # Cut the link
        if curr:
            nxt = curr.next
            curr.next = None
            curr = nxt

        result.append(part_head)

    return result


# ============================================
# TESTS
# ============================================

print("--- Split in Half ---")

head = build_ll([1, 2, 3, 4, 5])
first, second = split_in_half(head)
print("[1,2,3,4,5] → first:", ll_to_list(first), "second:", ll_to_list(second))
# first: [1,2,3], second: [4,5]

head = build_ll([1, 2, 3, 4])
first, second = split_in_half(head)
print("[1,2,3,4]   → first:", ll_to_list(first), "second:", ll_to_list(second))
# first: [1,2], second: [3,4]

head = build_ll([1])
first, second = split_in_half(head)
print("[1]         → first:", ll_to_list(first), "second:", ll_to_list(second))
# first: [1], second: []

print("\n--- Split into K Parts ---")

head = build_ll([1, 2, 3, 4, 5])
parts = split_list_to_parts(head, 3)
print("[1,2,3,4,5] k=3 →", [ll_to_list(p) for p in parts])
# [[1,2], [3,4], [5]]

head = build_ll([1, 2, 3])
parts = split_list_to_parts(head, 5)
print("[1,2,3] k=5 →", [ll_to_list(p) for p in parts])
# [[1], [2], [3], [], []]

head = build_ll([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
parts = split_list_to_parts(head, 3)
print("[1..10] k=3 →", [ll_to_list(p) for p in parts])
# [[1,2,3,4], [5,6,7], [8,9,10]]
