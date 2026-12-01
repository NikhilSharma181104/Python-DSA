"""
Group Anagrams
LeetCode 49 — https://leetcode.com/problems/group-anagrams/

Problem:
Strings ki list mein anagrams ko group karo.

Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
"""

# ============================================
# APPROACH 1: Sorted string as key
# Time: O(n * k log k), Space: O(n * k)
# ============================================

"""
Key Insight:
Anagrams ka sorted form same hota hai!

"eat" → sorted → "aet"
"tea" → sorted → "aet"  ← same key!
"tan" → sorted → "ant"
"ate" → sorted → "aet"  ← same key!
"nat" → sorted → "ant"  ← same key!
"bat" → sorted → "abt"

groups = {
    "aet": ["eat", "tea", "ate"],
    "ant": ["tan", "nat"],
    "abt": ["bat"]
}
"""

from collections import defaultdict

def group_anagrams_v1(strs):
    groups = defaultdict(list)
    for s in strs:
        key = ''.join(sorted(s))   # sorted string = group key
        groups[key].append(s)
    return list(groups.values())

# ============================================
# APPROACH 2: Frequency tuple as key (O(n*k))
# Time: O(n * k), Space: O(n * k)
# ============================================

"""
Key Insight:
Anagrams ki character frequency same hoti hai!

"eat" → freq → (1,0,0,0,1,0,...,1,0,0) → tuple
"tea" → freq → (1,0,0,0,1,0,...,1,0,0) → same tuple!

Tuple hashable hai, list nahi — isliye tuple use karo
"""

def group_anagrams_v2(strs):
    groups = defaultdict(list)
    for s in strs:
        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - ord('a')] += 1
        key = tuple(freq)   # list → tuple (hashable)
        groups[key].append(s)
    return list(groups.values())

# ============================================
# TEST
# ============================================

print("--- Group Anagrams ---")
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

print("Approach 1 (sorted key):")
result1 = group_anagrams_v1(strs)
for group in sorted(result1, key=len):
    print(" ", sorted(group))

print("\nApproach 2 (frequency key):")
result2 = group_anagrams_v2(strs)
for group in sorted(result2, key=len):
    print(" ", sorted(group))

# Edge cases
print("\nEdge cases:")
print(group_anagrams_v1([""]))        # [[""]]
print(group_anagrams_v1(["a"]))       # [["a"]]
print(group_anagrams_v1(["a", "b"]))  # [["a"], ["b"]]
