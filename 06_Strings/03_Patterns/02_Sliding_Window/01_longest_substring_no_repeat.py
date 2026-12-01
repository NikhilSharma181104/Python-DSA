"""
Longest Substring Without Repeating Characters
LeetCode 3 — https://leetcode.com/problems/longest-substring-without-repeating-characters/

Problem:
Bina repeating characters ke sabse lamba substring dhundo.

Input: s = "abcabcbb"
Output: 3 → "abc"

Input: s = "bbbbb"
Output: 1 → "b"

Input: s = "pwwkew"
Output: 3 → "wke"
"""

# ============================================
# APPROACH: Sliding Window + HashSet
# Time: O(n), Space: O(min(n, 26))
# ============================================

"""
Idea:
- Window = [left, right]
- Set mein current window ke characters rakho
- right expand karo
- Agar s[right] already in set → left shrink karo jab tak duplicate na jaye
- Max window size track karo

"a b c a b c b b"
  ↑           ↑
  l           r

Window: {a,b,c} → size 3
r moves to 'a' → duplicate!
Shrink: remove 'a' from left → l=1
Window: {b,c,a} → size 3
...
"""

def length_of_longest_substring(s):
    char_set = set()
    left = 0
    max_len = 0

    for right in range(len(s)):
        # Duplicate milne pe left shrink karo
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        char_set.add(s[right])
        max_len = max(max_len, right - left + 1)

    return max_len

# ============================================
# APPROACH 2: HashMap (last seen index store karo)
# Time: O(n), Space: O(n)
# ============================================

def length_of_longest_substring_v2(s):
    last_seen = {}   # char → last seen index
    left = 0
    max_len = 0

    for right in range(len(s)):
        if s[right] in last_seen and last_seen[s[right]] >= left:
            # Duplicate mila — left ko jump karo
            left = last_seen[s[right]] + 1

        last_seen[s[right]] = right
        max_len = max(max_len, right - left + 1)

    return max_len

# ============================================
# TEST
# ============================================

print("--- Longest Substring Without Repeating ---")
test_cases = [
    ("abcabcbb", 3),
    ("bbbbb", 1),
    ("pwwkew", 3),
    ("", 0),
    ("abcdef", 6),
    ("dvdf", 3),
]

for s, expected in test_cases:
    r1 = length_of_longest_substring(s)
    r2 = length_of_longest_substring_v2(s)
    status = "✓" if r1 == expected else "✗"
    print(f"{status} '{s}' → {r1} (set), {r2} (map), expected: {expected}")
