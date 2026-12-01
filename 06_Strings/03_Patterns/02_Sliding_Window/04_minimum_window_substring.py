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
Output: ""
"""

# ============================================
# APPROACH: Sliding Window + Frequency Map
# Time: O(n + m), Space: O(n + m)
# ============================================

"""
Idea:
- t ki frequency count karo (need)
- Window expand karo (right move karo)
- Jab window mein t ke saare chars aa jayein (formed == required):
    → window record karo
    → left shrink karo
- Minimum window track karo

"A D O B E C O D E B A N C",  t = "ABC"
 need = {A:1, B:1, C:1}, required = 3

right=0: 'A' → formed=1
right=3: 'B' → formed=2
right=5: 'C' → formed=3 ← valid window!
  window = "ADOBEC" (len 6) → record
  shrink: remove 'A' → formed=2 → stop

right=10: 'A' → formed=3 ← valid window!
  window = "DOBECODEBA" → shrink...
  eventually → "ODEBA" (len 5) → record
  shrink more → "DEBA" (len 4) → record
  shrink → "EBA" → missing C → stop

right=12: 'C' → formed=3 ← valid window!
  window = "EBANC" → shrink...
  → "BANC" (len 4) → record
  shrink → "ANC" → missing B → stop

Minimum = "BANC"
"""

from collections import Counter

def min_window(s, t):
    if not t or not s:
        return ""

    need = Counter(t)       # t mein har char ki required count
    have = {}               # current window mein har char ki count
    formed = 0              # kitne unique chars ki requirement poori hui
    required = len(need)    # kitne unique chars chahiye total

    left = 0
    min_len = float('inf')
    min_start = 0

    for right in range(len(s)):
        # Expand: right character window mein add karo
        ch = s[right]
        have[ch] = have.get(ch, 0) + 1

        # Check if this char's requirement is now fulfilled
        if ch in need and have[ch] == need[ch]:
            formed += 1

        # Shrink: jab tak window valid hai, left move karo
        while formed == required:
            # Update minimum window
            if right - left + 1 < min_len:
                min_len = right - left + 1
                min_start = left

            # Remove left character from window
            left_ch = s[left]
            have[left_ch] -= 1
            if left_ch in need and have[left_ch] < need[left_ch]:
                formed -= 1
            left += 1

    return "" if min_len == float('inf') else s[min_start:min_start + min_len]

# ============================================
# TEST
# ============================================

print("--- Minimum Window Substring ---")
print(min_window("ADOBECODEBANC", "ABC"))  # "BANC"
print(min_window("a", "a"))               # "a"
print(min_window("a", "aa"))              # ""
print(min_window("aa", "aa"))             # "aa"
print(min_window("bdab", "ab"))           # "ab"
