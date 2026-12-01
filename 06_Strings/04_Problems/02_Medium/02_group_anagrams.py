"""
Group Anagrams
LeetCode 49 — https://leetcode.com/problems/group-anagrams/

Problem:
Strings ki list mein anagrams ko group karo.

Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
"""

from collections import defaultdict

def group_anagrams(strs):
    """
    Time: O(n * k log k), Space: O(n * k)
    """
    groups = defaultdict(list)
    for s in strs:
        key = ''.join(sorted(s))
        groups[key].append(s)
    return list(groups.values())

print("--- Group Anagrams ---")
result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
for group in result:
    print(sorted(group))
