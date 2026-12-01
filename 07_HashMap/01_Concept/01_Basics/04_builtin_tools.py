"""
Built-in HashMap Tools
Counter, defaultdict, OrderedDict — DSA mein bahut kaam aate hain

Time: O(n) for building, O(1) for access
"""

# ============================================
# COUNTER — Frequency counting ka shortcut
# ============================================

from collections import Counter

print("--- Counter ---")

# From list
arr = [1, 2, 3, 2, 1, 3, 3, 4]
freq = Counter(arr)
print("Counter from list:", freq)
# Counter({3: 3, 1: 2, 2: 2, 4: 1})

# From string
s = "programming"
char_freq = Counter(s)
print("Counter from string:", char_freq)

# Most common elements
print("Top 3 most common:", freq.most_common(3))
# [(3, 3), (1, 2), (2, 2)]

# Access like dict
print("Count of 3:", freq[3])
print("Count of 99:", freq[99])   # 0 — no KeyError!

# Arithmetic on Counters
c1 = Counter([1, 2, 2, 3])
c2 = Counter([2, 3, 3, 4])
print("c1 + c2:", c1 + c2)   # add counts
print("c1 - c2:", c1 - c2)   # subtract (keep positive only)
print("c1 & c2:", c1 & c2)   # min of each
print("c1 | c2:", c1 | c2)   # max of each

# ============================================
# defaultdict — KeyError se bachao
# ============================================

from collections import defaultdict

print("\n--- defaultdict ---")

# Normal dict mein missing key → KeyError
d = {}
try:
    d["missing_key"] += 1
except KeyError as e:
    print("Normal dict KeyError:", e)

# defaultdict mein missing key → default value
freq = defaultdict(int)   # default = 0
arr = [1, 2, 3, 2, 1, 3, 3]
for num in arr:
    freq[num] += 1   # no KeyError!
print("defaultdict(int):", dict(freq))

# defaultdict(list) — grouping ke liye
groups = defaultdict(list)
data = [("fruit", "apple"), ("veggie", "carrot"), ("fruit", "banana"), ("veggie", "pea")]
for category, item in data:
    groups[category].append(item)
print("defaultdict(list):", dict(groups))

# defaultdict(set)
seen = defaultdict(set)
pairs = [(1, "a"), (2, "b"), (1, "c"), (2, "b")]
for key, val in pairs:
    seen[key].add(val)
print("defaultdict(set):", dict(seen))

# ============================================
# OrderedDict — insertion order guaranteed
# ============================================

from collections import OrderedDict

print("\n--- OrderedDict ---")

# Python 3.7+ mein normal dict bhi insertion order maintain karta hai
# OrderedDict tab useful hai jab move_to_end() chahiye (LRU Cache)

od = OrderedDict()
od["first"] = 1
od["second"] = 2
od["third"] = 3
print("OrderedDict:", od)

# Move to end (useful for LRU Cache)
od.move_to_end("first")
print("After move_to_end('first'):", od)

od.move_to_end("third", last=False)   # move to beginning
print("After move_to_end('third', last=False):", od)

# ============================================
# PRACTICAL: Which tool to use when?
# ============================================

print("\n--- Which Tool to Use? ---")

"""
dict:
- General key-value mapping
- When you need full control
- Example: index mapping, memoization

Counter:
- Frequency counting
- Top-k elements
- Example: most frequent element, anagram check

defaultdict(int):
- Frequency counting without get()
- Example: word count, char count

defaultdict(list):
- Grouping elements by key
- Example: group anagrams, group by category

defaultdict(set):
- Grouping unique elements
- Example: unique values per key

OrderedDict:
- LRU Cache implementation
- When order of insertion matters for logic
"""

# Quick comparison
arr = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]

# Using dict
freq1 = {}
for x in arr:
    freq1[x] = freq1.get(x, 0) + 1

# Using defaultdict
freq2 = defaultdict(int)
for x in arr:
    freq2[x] += 1

# Using Counter
freq3 = Counter(arr)

print("dict:", dict(sorted(freq1.items())))
print("defaultdict:", dict(sorted(freq2.items())))
print("Counter:", dict(sorted(freq3.items())))
print("All three give same result!")
