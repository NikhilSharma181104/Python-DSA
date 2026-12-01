"""
Longest Common Prefix
LeetCode 14 — https://leetcode.com/problems/longest-common-prefix/

Problem:
Strings ki list mein sabse lamba common prefix dhundo.

Input: strs = ["flower","flow","flight"]
Output: "fl"

Input: strs = ["dog","racecar","car"]
Output: "" (no common prefix)
"""

# ============================================
# APPROACH: Vertical scanning
# Time: O(n * m) — n = strings, m = min length
# Space: O(1)
# ============================================

def longest_common_prefix(strs):
    if not strs:
        return ""

    prefix = strs[0]

    for s in strs[1:]:
        # Jab tak prefix match nahi karta, chota karte jao
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""

    return prefix

print("--- Longest Common Prefix ---")
print(longest_common_prefix(["flower", "flow", "flight"]))  # "fl"
print(longest_common_prefix(["dog", "racecar", "car"]))     # ""
print(longest_common_prefix(["interview", "inter", "internal"])) # "inter"
print(longest_common_prefix(["a"]))                         # "a"
