"""
zip() - Multiple arrays ko ek saath iterate karo
Parallel iteration ka clean way

Time: O(min(n, m)), Space: O(1)
"""

names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]
grades = ["B", "A", "C"]

# ============================================
# BASIC zip
# ============================================

print("--- Basic zip ---")
for name, score in zip(names, scores):
    print(f"{name}: {score}")

# ============================================
# THREE ARRAYS
# ============================================

print("\n--- Three arrays ---")
for name, score, grade in zip(names, scores, grades):
    print(f"{name}: {score} ({grade})")

# ============================================
# zip STOPS AT SHORTEST
# ============================================

print("\n--- Stops at shortest ---")
a = [1, 2, 3, 4, 5]
b = [10, 20, 30]        # Shorter
for x, y in zip(a, b):
    print(x, y)         # Only 3 pairs

# ============================================
# CONVERT TO LIST / DICT
# ============================================

print("\n--- Convert to dict ---")
student_scores = dict(zip(names, scores))
print("Dict:", student_scores)

print("\n--- List of tuples ---")
pairs = list(zip(names, scores))
print("Pairs:", pairs)

# ============================================
# UNZIP (zip with *)
# ============================================

print("\n--- Unzip ---")
zipped = [(1, 'a'), (2, 'b'), (3, 'c')]
nums, letters = zip(*zipped)
print("nums:", nums)
print("letters:", letters)

# ============================================
# PRACTICAL: Compare two arrays
# ============================================

print("\n--- Compare arrays ---")
arr1 = [1, 2, 3, 4, 5]
arr2 = [1, 2, 9, 4, 5]

diffs = [(i, a, b) for i, (a, b) in enumerate(zip(arr1, arr2)) if a != b]

"""
DRY RUN:
--------
Step 1: zip(arr1, arr2) pairs them up index by index
        → [(1,1), (2,2), (3,9), (4,4), (5,5)]

Step 2: enumerate(...) adds index to each pair
        → [(0, (1,1)), (1, (2,2)), (2, (3,9)), (3, (4,4)), (4, (5,5))]

Step 3: for i, (a, b) in ... unpacks each as:
        i=0, a=1, b=1  → a==b → SKIP
        i=1, a=2, b=2  → a==b → SKIP
        i=2, a=3, b=9  → a!=b → KEEP → (2, 3, 9)
        i=3, a=4, b=4  → a==b → SKIP
        i=4, a=5, b=5  → a==b → SKIP

Step 4: Result → [(2, 3, 9)]
        meaning: at index 2, arr1 has 3, arr2 has 9
"""

print("Differences (index, arr1, arr2):", diffs)

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): Given two arrays, return element-wise sum
# Input: a = [1, 2, 3], b = [4, 5, 6]
# Output: [5, 7, 9]
def element_sum(a, b):
    return [i + j for i, j in zip(a, b)]

# Problem 2 (Medium): Check if two strings are anagrams using zip on sorted
# Input: s1 = "listen", s2 = "silent"
# Output: True
def is_anagram(s1, s2):
    return all(a == b for a, b in zip(sorted(s1), sorted(s2))) and len(s1) == len(s2)

"""
Step 1: sorted(s1) → sorted("listen") → ['e', 'i', 'l', 'n', 's', 't']
        sorted(s2) → sorted("silent") → ['e', 'i', 'l', 'n', 's', 't']

Step 2: zip(sorted(s1), sorted(s2))
        → [('e','e'), ('i','i'), ('l','l'), ('n','n'), ('s','s'), ('t','t')]

Step 3: all(a == b for a, b in ...)
        'e'=='e' → True
        'i'=='i' → True
        'l'=='l' → True
        'n'=='n' → True
        's'=='s' → True
        't'=='t' → True
        all(...) → True

Step 4: len(s1) == len(s2)
        len("listen") == len("silent") → 6 == 6 → True

Step 5: True and True → True ✅
"""
