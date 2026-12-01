"""
LRU Cache
LeetCode 146 — https://leetcode.com/problems/lru-cache/

Problem:
LRU (Least Recently Used) Cache implement karo.
- get(key): value return karo, -1 if not found
- put(key, value): insert/update karo
  Agar capacity full ho → least recently used item remove karo

Both operations O(1) mein hone chahiye.

Input:
LRUCache(2)  ← capacity = 2
put(1, 1)    ← cache = {1:1}
put(2, 2)    ← cache = {1:1, 2:2}
get(1)       ← return 1, cache = {2:2, 1:1} (1 recently used)
put(3, 3)    ← 2 is LRU → evict 2, cache = {1:1, 3:3}
get(2)       ← return -1 (not found)
get(3)       ← return 3
put(4, 4)    ← 1 is LRU → evict 1, cache = {3:3, 4:4}
get(1)       ← return -1
get(3)       ← return 3
get(4)       ← return 4
"""

# ============================================
# APPROACH: OrderedDict
# Time: O(1) for get and put
# Space: O(capacity)
# ============================================

"""
OrderedDict:
- Insertion order maintain karta hai
- move_to_end() → O(1) mein element ko end pe move karo
- popitem(last=False) → O(1) mein oldest (LRU) element remove karo

Strategy:
- Most recently used → end mein
- Least recently used → beginning mein
- get: element ko end pe move karo (recently used)
- put: end mein add karo, agar capacity full → beginning se remove karo
"""

from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()   # {key: value}

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        # Recently used → end pe move karo
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)   # update → recently used
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            # LRU = beginning wala element → remove karo
            self.cache.popitem(last=False)

# ============================================
# TEST
# ============================================

print("--- LRU Cache ---")
cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
print("get(1):", cache.get(1))   # 1
cache.put(3, 3)                  # evicts key 2
print("get(2):", cache.get(2))   # -1 (evicted)
print("get(3):", cache.get(3))   # 3
cache.put(4, 4)                  # evicts key 1
print("get(1):", cache.get(1))   # -1 (evicted)
print("get(3):", cache.get(3))   # 3
print("get(4):", cache.get(4))   # 4
