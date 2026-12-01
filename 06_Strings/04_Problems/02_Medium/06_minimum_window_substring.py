"""
Minimum Window Substring
LeetCode 76 — https://leetcode.com/problems/minimum-window-substring/

Problem:
s mein sabse chota window dhundo jo t ke saare characters contain kare.

Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"

Input: s = "a", t = "a"
Output: "a"

Input: s = "a", t = "aa"
Output: "" (not possible)
"""

# ============================================
# APPROACH: Sliding Window + Frequency Map
# Time: O(n + m), Space: O(n + m)
# ============================================

"""
Idea:
- t ki frequency count karo
- Window expand karo (right move)
- Jab window mein t ke saare chars aa jayein → shrink karo (left move)
- Minimum window track karo

"ADOBECODEBANC", t="ABC"
need = {A:1, B:1, C:1}

Expand jab tak A, B, C sab na aa jayein:
Window "ADOBEC" → has A, B, C → valid!
Shrink: remove 'A' → "DOBEC" → missing A → stop
Record "ADOBEC" (length 6)

Continue expanding...
Window "DOBECODEBA" → has A, B, C → valid!
Shrink: remove 'D' → "OBECODEBA" → still valid
Shrink: remove 'O' → "BECODEBA" → still valid
...
Window "BANC" → has A, B, C → valid!
Shrink: remove 'B' → "ANC" → missing B → stop
Record "BANC" (length 4) ← minimum!
"""

from collections import Counter

def min_window(s, t):
    if not t or not s:
        return ""

    need = Counter(t)
    have = {}
    formed = 0          # kitne unique chars ki requirement poori hui
    required = len(need)  # kitne unique chars chahiye

    left = 0
    min_len = float('inf')
    min_start = 0

    for right in range(len(s)):
        ch = s[right]
        have[ch] = have.get(ch, 0) + 1

        # Check if this char's requirement is fulfilled
        if ch in need and have[ch] == need[ch]:
            formed += 1

        # Shrink window jab valid ho
        while formed == required:
            # Update minimum window
            if right - left + 1 < min_len:
                min_len = right - left + 1
                min_start = left

            # Remove left character
            left_ch = s[left]
            have[left_ch] -= 1
            if left_ch in need and have[left_ch] < need[left_ch]:
                formed -= 1
            left += 1

    return "" if min_len == float('inf') else s[min_start:min_start + min_len]

print("--- Minimum Window Substring ---")
print(min_window("ADOBECODEBANC", "ABC"))  # "BANC"
print(min_window("a", "a"))               # "a"
print(min_window("a", "aa"))              # ""
print(min_window("aa", "aa"))             # "aa"
