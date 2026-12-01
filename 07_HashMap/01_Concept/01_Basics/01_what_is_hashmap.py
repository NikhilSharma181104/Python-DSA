"""
HashMap Basics - What is a HashMap?
dict, set, aur unki fundamental properties

Time: O(1) average for insert, search, delete
Space: O(n)
"""

# ============================================
# WHAT IS A HASHMAP? (HashMap kya hai?)
# ============================================

"""
HashMap = Key-Value store
- Key se value O(1) mein milti hai
- Key unique hoti hai
- Python mein dict = HashMap

Internally:
key → hash(key) → index → value stored at index

"raj" → hash("raj") → 5 → arr[5] = 95
"""

# ============================================
# DICT — Python ka HashMap
# ============================================

print("--- dict (HashMap) ---")

# Create
student = {
    "name": "Raj",
    "age": 20,
    "marks": 95
}
print("Student:", student)

# Access
print("Name:", student["name"])          # O(1)
print("Age:", student.get("age"))        # O(1) — safe (no KeyError)
print("City:", student.get("city", "N/A"))  # default value if key missing

# Update
student["marks"] = 98
print("Updated marks:", student["marks"])

# Add new key
student["city"] = "Delhi"
print("After adding city:", student)

# Delete
del student["city"]
print("After deleting city:", student)

# Check key exists
print("'name' in student:", "name" in student)   # O(1)
print("'city' in student:", "city" in student)   # O(1)

# ============================================
# SET — Python ka HashSet
# ============================================

print("\n--- set (HashSet) ---")

# Create
nums = {1, 2, 3, 4, 5}
print("Set:", nums)

# Add
nums.add(6)
nums.add(3)   # duplicate — ignored
print("After add(6), add(3):", nums)

# Remove
nums.remove(1)
print("After remove(1):", nums)

# Membership check — O(1)
print("3 in nums:", 3 in nums)
print("10 in nums:", 10 in nums)

# ============================================
# DICT vs SET vs LIST
# ============================================

print("\n--- Comparison ---")

"""
dict:
- Key-value pairs
- Key unique, value can repeat
- Use: frequency count, index mapping, grouping

set:
- Only values (no keys)
- All values unique
- Use: duplicate check, membership, union/intersection

list:
- Ordered, indexed
- Duplicates allowed
- Use: when order matters, index access needed
"""

# Membership check comparison
import time

large_list = list(range(100000))
large_set = set(range(100000))
large_dict = {i: i for i in range(100000)}

target = 100000

# List search: O(n)
start = time.time()
_ = target in large_list
list_time = time.time() - start

# Set search: O(1)
start = time.time()
_ = target in large_set
set_time = time.time() - start

print(f"List search time:  {list_time:.6f}s")
print(f"Set search time:   {set_time:.6f}s")
print("Set is much faster for membership checks!")

# ============================================
# HASHABLE vs NON-HASHABLE
# ============================================

print("\n--- Hashable Keys ---")

"""
HashMap keys HASHABLE hone chahiye:
✅ int, float, str, tuple — hashable
❌ list, dict, set — NOT hashable (mutable)
"""

# Valid keys
d = {}
d[1] = "int key"
d["hello"] = "string key"
d[(1, 2)] = "tuple key"
print("Valid keys:", d)

# Invalid key — will raise TypeError
try:
    d[[1, 2]] = "list key"
except TypeError as e:
    print("List as key → TypeError:", e)

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
HashMap (dict):
- Key-value pairs
- O(1) insert, search, delete
- Keys must be hashable
- Python dict maintains insertion order (Python 3.7+)

HashSet (set):
- Unique values only
- O(1) membership check
- No duplicates

Use HashMap when: key-value mapping chahiye
Use HashSet when: sirf unique elements chahiye / membership check
"""
