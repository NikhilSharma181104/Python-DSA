"""
Minimum Window Substring — HashMap Version
LeetCode 76 — https://leetcode.com/problems/minimum-window-substring/

Input:  s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"

Input:  s = "a", t = "a"
Output: "a"

Input:  s = "a", t = "aa"
Output: ""

Approach: Sliding Window + Two HashMaps
- need: frequency of chars required (from t)
- have: frequency of chars in current window
- formed: count of chars that meet their required frequency
- Expand right, shrink left when all chars satisfied

Time: O(n + m)
Space: O(n + m)
"""

from collections import Counter

# ============================================
# SOLUTION
# ============================================

def min_window(s, t):
    """
    Two pointers + two frequency maps.

    formed = number of unique chars in t that are
             currently satisfied in the window.
    When formed == required → valid window → try to shrink.

    Time: O(n + m)
    Space: O(n + m)
    """
    if not t or not s:
        return ""

    need = Counter(t)          # required frequencies
    have = {}                  # current window frequencies
    formed = 0
    required = len(need)       # unique chars in t

    left = 0
    min_len = float('inf')
    min_start = 0

    for right in range(len(s)):
        ch = s[right]
        have[ch] = have.get(ch, 0) + 1

        # Check if this char's requirement is now met
        if ch in need and have[ch] == need[ch]:
            formed += 1

        # Shrink window while all requirements are met
        while formed == required:
            window_len = right - left + 1
            if window_len < min_len:
                min_len = window_len
                min_start = left

            # Remove leftmost char
            left_ch = s[left]
            have[left_ch] -= 1
            if left_ch in need and have[left_ch] < need[left_ch]:
                formed -= 1
            left += 1

    return "" if min_len == float('inf') else s[min_start:min_start + min_len]


# ============================================
# TESTS
# ============================================

print("--- Minimum Window Substring (HashMap) ---")
print(min_window("ADOBECODEBANC", "ABC"))   # "BANC"
print(min_window("a", "a"))                 # "a"
print(min_window("a", "aa"))                # ""
print(min_window("aa", "aa"))               # "aa"
print(min_window("cabwefgewcwaefgcf", "cae"))  # "cwae"
