"""
Group Anagrams
LeetCode 49 — https://leetcode.com/problems/group-anagrams/

Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
"""

from collections import defaultdict

def group_anagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        key = ''.join(sorted(s))
        groups[key].append(s)
    return list(groups.values())

print("--- Group Anagrams ---")
result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
for group in result:
    print(" ", sorted(group))
