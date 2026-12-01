"""
LRU Cache
LeetCode 146 — https://leetcode.com/problems/lru-cache/

Design a data structure that follows LRU (Least Recently Used) eviction policy.

Operations:
  get(key)        → return value if exists, else -1
  put(key, value) → insert/update; evict LRU if capacity exceeded

Both operations must be O(1).

Approach: HashMap + Doubly Linked List
- HashMap: key → node (O(1) access)
- DLL: maintains order (most recent at head, LRU at tail)
- On get/put: move node to head
- On evict: remove tail node
"""

class DLLNode:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}   # key → node

        # Dummy head and tail — simplify edge cases
        self.head = DLLNode()   # most recent side
        self.tail = DLLNode()   # LRU side
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        """DLL se node remove karo"""
        node.prev.next = node.next
        node.next.prev = node.prev

    def _insert_at_head(self, node):
        """Node ko head ke baad insert karo (most recently used)"""
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        """
        O(1) — HashMap se node lo, move to head
        """
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._insert_at_head(node)
        return node.val

    def put(self, key, value):
        """
        O(1) — Insert/update, evict LRU if needed
        """
        if key in self.cache:
            self._remove(self.cache[key])

        node = DLLNode(key, value)
        self.cache[key] = node
        self._insert_at_head(node)

        if len(self.cache) > self.capacity:
            # Evict LRU (node before dummy tail)
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]


# ============================================
# TESTS
# ============================================

print("--- LRU Cache ---")

lru = LRUCache(2)
lru.put(1, 1)
lru.put(2, 2)
print(lru.get(1))    # 1
lru.put(3, 3)        # evicts key 2
print(lru.get(2))    # -1 (evicted)
lru.put(4, 4)        # evicts key 1
print(lru.get(1))    # -1 (evicted)
print(lru.get(3))    # 3
print(lru.get(4))    # 4

print()
lru2 = LRUCache(1)
lru2.put(2, 1)
print(lru2.get(2))   # 1
lru2.put(3, 2)       # evicts key 2
print(lru2.get(2))   # -1
print(lru2.get(3))   # 2
