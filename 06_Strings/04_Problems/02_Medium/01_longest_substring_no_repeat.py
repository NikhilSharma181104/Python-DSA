"""
Longest Substring Without Repeating Characters
LeetCode 3 — https://leetcode.com/problems/longest-substring-without-repeating-characters/

Problem:
Bina repeating characters ke sabse lamba substring ka length return karo.

Input: s = "abcabcbb"
Output: 3 → "abc"

Input: s = "bbbbb"
Output: 1 → "b"
"""

def length_of_longest_substring(s):
    """
    Sliding Window + HashMap
    Time: O(n), Space: O(n)
    """
    last_seen = {}
    left = 0
    max_len = 0

    for right in range(len(s)):
        if s[right] in last_seen and last_seen[s[right]] >= left:
            left = last_seen[s[right]] + 1
        last_seen[s[right]] = right
        max_len = max(max_len, right - left + 1)

    return max_len

print("--- Longest Substring Without Repeating ---")
print(length_of_longest_substring("abcabcbb"))  # 3
print(length_of_longest_substring("bbbbb"))     # 1
print(length_of_longest_substring("pwwkew"))    # 3
print(length_of_longest_substring(""))          # 0
