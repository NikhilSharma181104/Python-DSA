"""
Minimum Window Substring — Hard Version (with explanation)
LeetCode 76 — https://leetcode.com/problems/minimum-window-substring/

Already solved in Medium section.
Yahan detailed dry run aur edge cases hain.
"""

from collections import Counter

def min_window(s, t):
    """
    Time: O(n + m)
    Space: O(n + m)
    """
    if not t or not s:
        return ""

    need = Counter(t)
    have = {}
    formed = 0
    required = len(need)
    left = 0
    min_len = float('inf')
    min_start = 0

    for right in range(len(s)):
        ch = s[right]
        have[ch] = have.get(ch, 0) + 1
        if ch in need and have[ch] == need[ch]:
            formed += 1

        while formed == required:
            if right - left + 1 < min_len:
                min_len = right - left + 1
                min_start = left
            left_ch = s[left]
            have[left_ch] -= 1
            if left_ch in need and have[left_ch] < need[left_ch]:
                formed -= 1
            left += 1

    return "" if min_len == float('inf') else s[min_start:min_start + min_len]

# ============================================
# DRY RUN
# ============================================

"""
s = "ADOBECODEBANC", t = "ABC"
need = {A:1, B:1, C:1}, required = 3

right=0: ch='A', have={A:1}, A fulfilled → formed=1
right=1: ch='D', have={A:1,D:1}
right=2: ch='O', have={...,O:1}
right=3: ch='B', have={...,B:1}, B fulfilled → formed=2
right=4: ch='E', have={...,E:1}
right=5: ch='C', have={...,C:1}, C fulfilled → formed=3

formed==required → shrink!
  window = s[0:6] = "ADOBEC", len=6 → min_len=6, min_start=0
  remove s[0]='A' → have[A]=0 < need[A]=1 → formed=2
  left=1

right=6: ch='O'
right=7: ch='D'
right=8: ch='E'
right=9: ch='B', have[B]=2
right=10: ch='A', have[A]=1, A fulfilled → formed=3

formed==required → shrink!
  window = s[1:11] = "DOBECODEBA", len=10 → no update (10 > 6)
  remove s[1]='D' → formed still 3, left=2
  window = s[2:11] = "OBECODEBA", len=9 → no update
  remove s[2]='O' → formed still 3, left=3
  ...continues shrinking...
  window = s[6:11] = "ODEBA", len=5 → no update (5 < 6) → min_len=5, min_start=6
  remove s[6]='O' → formed still 3, left=7
  window = s[7:11] = "DEBA", len=4 → min_len=4, min_start=7
  remove s[7]='D' → formed still 3, left=8
  window = s[8:11] = "EBA", len=3 → missing C → formed=2, left=9

right=11: ch='N'
right=12: ch='C', have[C]=2, C fulfilled → formed=3

formed==required → shrink!
  window = s[9:13] = "BANC", len=4 → no update (4 == 4)
  remove s[9]='B' → have[B]=1 < need[B]=... wait have[B]=2-1=1 == need[B]=1 → formed still 3
  window = s[10:13] = "ANC", len=3 → min_len=3? No, missing B now
  remove s[10]='A' → have[A]=0 < need[A]=1 → formed=2, left=11

Final: min_start=9, min_len=4 → s[9:13] = "BANC"
"""

print("--- Minimum Window Substring (Hard) ---")
print(min_window("ADOBECODEBANC", "ABC"))  # "BANC"
print(min_window("a", "b"))               # ""
