"""
Group Anagrams
LeetCode 49: https://leetcode.com/problems/group-anagrams/
Difficulty: Medium

Group strings that are anagrams of each other.

Test Cases:
1. ["eat","tea","tan","ate","nat","bat"]  -> [["eat","tea","ate"],["tan","nat"],["bat"]]
2. [""]   -> [[""]]
3. ["a"]  -> [["a"]]
"""

from collections import defaultdict

# ============================================================
# BRUTE FORCE
# Time: O(n² * k log k) | Space: O(n)
# Compare every pair of strings by sorting both — group matches
# ============================================================
def group_anagrams_brute(strs):
    n = len(strs)
    visited = [False] * n
    result = []
    for i in range(n):
        if visited[i]:
            continue
        group = [strs[i]]
        visited[i] = True
        for j in range(i+1, n):
            if not visited[j] and sorted(strs[i]) == sorted(strs[j]):
                group.append(strs[j])
                visited[j] = True
        result.append(group)
    return result

# ============================================================
# BETTER — Sort Each String as Key
# Time: O(n * k log k) | Space: O(n * k)
# Improvement: sort each string to get a canonical key.
# All anagrams share the same sorted key → group by key in a dict.
# ============================================================
def group_anagrams_sort(strs):
    groups = defaultdict(list)
    for s in strs:
        key = ''.join(sorted(s))   # O(k log k) per string
        groups[key].append(s)
    return list(groups.values())

# ============================================================
# OPTIMAL — Character Count as Key
# Time: O(n * k) | Space: O(n * k)
# Improvement: instead of sorting (O(k log k)), count 26 character
# frequencies (O(k)) and use the count tuple as the key.
# ============================================================
def group_anagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        count = [0] * 26
        for c in s:
            count[ord(c) - ord('a')] += 1
        groups[tuple(count)].append(s)   # Tuple is hashable
    return list(groups.values())


print(group_anagrams(["eat","tea","tan","ate","nat","bat"]))
# [['eat','tea','ate'], ['tan','nat'], ['bat']]
print(group_anagrams([""]))   # [['']]
print(group_anagrams(["a"]))  # [['a']]
