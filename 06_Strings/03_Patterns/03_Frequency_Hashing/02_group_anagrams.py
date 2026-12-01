"""
Group Anagrams
LeetCode 49 — https://leetcode.com/problems/group-anagrams/

Problem:
Strings ki list mein se anagrams ko group karo.

Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
"""

# ============================================
# APPROACH: HashMap with sorted string as key
# Time: O(n * k log k) — k = avg string length
# Space: O(n * k)
# ============================================

"""
Idea:
- Har string ko sort karo → anagrams ka sorted form same hoga
- Sorted string ko key banao, original strings ko value mein group karo

"eat" → sorted → "aet"
"tea" → sorted → "aet"  ← same key!
"tan" → sorted → "ant"
"ate" → sorted → "aet"  ← same key!
"nat" → sorted → "ant"  ← same key!
"bat" → sorted → "abt"

HashMap:
"aet" → ["eat", "tea", "ate"]
"ant" → ["tan", "nat"]
"abt" → ["bat"]
"""

from collections import defaultdict

def group_anagrams(strs):
    groups = defaultdict(list)

    for s in strs:
        key = ''.join(sorted(s))   # sorted string = key
        groups[key].append(s)

    return list(groups.values())

# ============================================
# APPROACH 2: Frequency tuple as key
# Time: O(n * k), Space: O(n * k)
# ============================================

def group_anagrams_v2(strs):
    groups = defaultdict(list)

    for s in strs:
        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - ord('a')] += 1
        key = tuple(freq)   # list hashable nahi, tuple hai
        groups[key].append(s)

    return list(groups.values())

# ============================================
# TEST
# ============================================

print("--- Group Anagrams ---")
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
result = group_anagrams(strs)
print("Sorted key approach:")
for group in result:
    print(" ", sorted(group))

result2 = group_anagrams_v2(strs)
print("Frequency key approach:")
for group in result2:
    print(" ", sorted(group))
