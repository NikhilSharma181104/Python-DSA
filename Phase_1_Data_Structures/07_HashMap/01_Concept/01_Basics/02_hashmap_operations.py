"""
HashMap Operations — CRUD
Create, Read, Update, Delete + iteration

Time: O(1) average for all operations
"""

# ============================================
# CREATE
# ============================================

print("--- Create ---")

# Method 1: Literal
d1 = {"a": 1, "b": 2, "c": 3}
print("Literal:", d1)

# Method 2: dict() constructor
d2 = dict(a=1, b=2, c=3)
print("dict():", d2)

# Method 3: From list of tuples
d3 = dict([("a", 1), ("b", 2), ("c", 3)])
print("From tuples:", d3)

# Method 4: dict comprehension
d4 = {i: i**2 for i in range(1, 6)}
print("Comprehension:", d4)

# Method 5: Empty dict
d5 = {}
print("Empty:", d5)

# ============================================
# READ
# ============================================

print("\n--- Read ---")
d = {"name": "Raj", "age": 20, "city": "Delhi"}

# Direct access — KeyError if missing
print("d['name']:", d["name"])

# .get() — safe, returns None or default
print("d.get('age'):", d.get("age"))
print("d.get('marks'):", d.get("marks"))           # None
print("d.get('marks', 0):", d.get("marks", 0))     # default 0

# All keys
print("Keys:", list(d.keys()))

# All values
print("Values:", list(d.values()))

# All key-value pairs
print("Items:", list(d.items()))

# Check key exists
print("'name' in d:", "name" in d)
print("'marks' in d:", "marks" in d)

# Length
print("len(d):", len(d))

# ============================================
# UPDATE
# ============================================

print("\n--- Update ---")
d = {"a": 1, "b": 2}

# Update existing key
d["a"] = 99
print("After d['a']=99:", d)

# Add new key
d["c"] = 3
print("After d['c']=3:", d)

# Update multiple keys at once
d.update({"b": 20, "d": 4})
print("After update():", d)

# setdefault — set only if key doesn't exist
d.setdefault("e", 5)
d.setdefault("a", 0)   # 'a' already exists — no change
print("After setdefault:", d)

# ============================================
# DELETE
# ============================================

print("\n--- Delete ---")
d = {"a": 1, "b": 2, "c": 3, "d": 4}

# del — KeyError if missing
del d["a"]
print("After del d['a']:", d)

# pop() — returns value, KeyError if missing (unless default given)
val = d.pop("b")
print(f"pop('b') returned: {val}, dict: {d}")

val2 = d.pop("z", -1)   # safe pop with default
print(f"pop('z', -1) returned: {val2}")

# popitem() — removes and returns last inserted item
item = d.popitem()
print(f"popitem() returned: {item}, dict: {d}")

# clear() — remove all
d.clear()
print("After clear():", d)

# ============================================
# ITERATION
# ============================================

print("\n--- Iteration ---")
d = {"name": "Raj", "age": 20, "city": "Delhi"}

# Iterate over keys
print("Keys:")
for key in d.keys():
    print(f"  {key}")

# Iterate over values
print("Values:")
for val in d.values():
    print(f"  {val}")

# Iterate over key-value pairs
print("Items:")
for key, val in d.items():
    print(f"  {key}: {val}")

# ============================================
# FREQUENCY COUNT PATTERN (Most common use)
# ============================================

print("\n--- Frequency Count ---")
arr = [1, 2, 3, 2, 1, 3, 3, 4]

freq = {}
for num in arr:
    freq[num] = freq.get(num, 0) + 1

print("Array:", arr)
print("Frequency:", freq)

# Most frequent element
max_key = max(freq, key=freq.get)
print("Most frequent:", max_key, "→", freq[max_key], "times")
