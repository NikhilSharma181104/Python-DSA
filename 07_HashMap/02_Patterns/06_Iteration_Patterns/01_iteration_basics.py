"""
HashMap / HashSet Iteration Patterns
Keys, Values, Items, Sort, Filter, Invert, Enumerate

Time: O(n) iterate, O(n log n) sort
Space: O(1) iterate, O(n) sort/filter
"""

# ============================================
# BASIC ITERATION
# ============================================

print("--- Basic Iteration ---")

d = {"name": "Raj", "age": 20, "city": "Delhi", "marks": 95}

# Iterate keys
print("Keys:")
for key in d:                  # same as d.keys()
    print(f"  {key}")

# Iterate values
print("Values:")
for val in d.values():
    print(f"  {val}")

# Iterate key-value pairs
print("Items:")
for key, val in d.items():
    print(f"  {key}: {val}")


# ============================================
# SORT BY VALUE
# ============================================

print("\n--- Sort by Value ---")

freq = {"apple": 3, "banana": 1, "cherry": 5, "date": 2}

# Ascending
asc = sorted(freq.items(), key=lambda x: x[1])
print("Ascending:", asc)

# Descending
desc = sorted(freq.items(), key=lambda x: x[1], reverse=True)
print("Descending:", desc)

# Just keys sorted by value
keys_by_val = sorted(freq, key=freq.get, reverse=True)
print("Keys by value (desc):", keys_by_val)


# ============================================
# SORT BY KEY
# ============================================

print("\n--- Sort by Key ---")

scores = {"charlie": 85, "alice": 92, "bob": 78}
sorted_by_key = dict(sorted(scores.items()))
print("Sorted by key:", sorted_by_key)


# ============================================
# FILTER
# ============================================

print("\n--- Filter ---")

freq = {"a": 1, "b": 3, "c": 2, "d": 5, "e": 1}

# Keys with value > 1
high_freq = {k: v for k, v in freq.items() if v > 1}
print("Freq > 1:", high_freq)

# Keys only
high_keys = [k for k, v in freq.items() if v > 2]
print("Keys with freq > 2:", high_keys)


# ============================================
# MAX / MIN BY VALUE
# ============================================

print("\n--- Max / Min by Value ---")

freq = {"a": 3, "b": 1, "c": 5, "d": 2}

max_key = max(freq, key=freq.get)
min_key = min(freq, key=freq.get)
print("Max freq key:", max_key, "→", freq[max_key])   # c → 5
print("Min freq key:", min_key, "→", freq[min_key])   # b → 1


# ============================================
# INVERT DICTIONARY
# ============================================

print("\n--- Invert Dictionary ---")

original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
print("Original:", original)
print("Inverted:", inverted)

# Careful: if values are not unique, last key wins
d_dup = {"a": 1, "b": 1, "c": 2}
inv_dup = {v: k for k, v in d_dup.items()}
print("With duplicates:", inv_dup)   # {1: 'b', 2: 'c'} — 'a' overwritten


# ============================================
# ENUMERATE OVER DICT
# ============================================

print("\n--- Enumerate over Dict ---")

d = {"x": 10, "y": 20, "z": 30}
for i, (key, val) in enumerate(d.items()):
    print(f"  [{i}] {key} = {val}")


# ============================================
# SET ITERATION
# ============================================

print("\n--- Set Iteration ---")

s = {3, 1, 4, 1, 5, 9, 2, 6}   # duplicates removed
print("Set:", s)

# Sorted iteration
print("Sorted:", sorted(s))

# Filter
evens = {x for x in s if x % 2 == 0}
print("Even elements:", evens)
