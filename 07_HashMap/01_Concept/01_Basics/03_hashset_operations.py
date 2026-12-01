"""
HashSet Operations
add, remove, membership, union, intersection, difference

Time: O(1) for add/remove/membership
Space: O(n)
"""

# ============================================
# CREATE
# ============================================

print("--- Create ---")

s1 = {1, 2, 3, 4, 5}
print("Literal:", s1)

s2 = set([1, 2, 2, 3, 3, 3])   # duplicates removed!
print("From list (duplicates removed):", s2)

s3 = set("hello")   # unique characters
print("From string:", s3)

s4 = set()   # empty set — NOT {} (that's empty dict!)
print("Empty set:", s4, type(s4))

# ============================================
# ADD & REMOVE
# ============================================

print("\n--- Add & Remove ---")
s = {1, 2, 3, 8, 9}

s.add(4)
s.add(2)   # duplicate — ignored silently
print("After add(4), add(2):", s)

s.remove(1)   # KeyError if not found
print("After remove(1):", s)

s.discard(99)   # safe remove — no error if not found
print("After discard(99):", s)

popped = s.pop()   # removes arbitrary element
print(f"pop() returned: {popped}, set: {s}")

# ============================================
# MEMBERSHIP — O(1)
# ============================================

print("\n--- Membership ---")
s = {10, 20, 30, 40, 50}
print("20 in s:", 20 in s)    # True
print("99 in s:", 99 in s)    # False
print("99 not in s:", 99 not in s)  # True

# ============================================
# SET OPERATIONS (Math operations)
# ============================================

print("\n--- Set Operations ---")
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print("A:", A)
print("B:", B)

# Union — A ya B mein jo bhi hai
print("A | B (union):", A | B)
print("A.union(B):", A.union(B))

# Intersection — A aur B dono mein jo hai
print("A & B (intersection):", A & B)
print("A.intersection(B):", A.intersection(B))

# Difference — A mein hai but B mein nahi
print("A - B (difference):", A - B)
print("A.difference(B):", A.difference(B))

# Symmetric Difference — sirf ek mein hai (dono mein nahi)
print("A ^ B (symmetric diff):", A ^ B)
print("A.symmetric_difference(B):", A.symmetric_difference(B))

# ============================================
# SUBSET & SUPERSET
# ============================================

print("\n--- Subset & Superset ---")
A = {1, 2, 3}
B = {1, 2, 3, 4, 5}

print("A.issubset(B):", A.issubset(B))     # True — A ⊆ B
print("B.issuperset(A):", B.issuperset(A)) # True — B ⊇ A
print("A.isdisjoint({6,7}):", A.isdisjoint({6, 7}))  # True — no common elements

# ============================================
# PRACTICAL USE CASES
# ============================================

print("\n--- Practical Use Cases ---")

# 1. Remove duplicates from list
arr = [1, 2, 2, 3, 3, 3, 4]
unique = list(set(arr))
print("Remove duplicates:", unique)

# 2. Fast membership check
valid_users = {"raj", "priya", "amit", "sneha"}
user = "raj"
print(f"Is '{user}' valid?", user in valid_users)  # O(1)

# 3. Find common elements
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
common = set(list1) & set(list2)
print("Common elements:", common)

# 4. Find unique elements across two lists
all_unique = set(list1) | set(list2)
print("All unique elements:", all_unique)
