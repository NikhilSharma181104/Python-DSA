"""
First Unique Character in a String
LeetCode 387 — https://leetcode.com/problems/first-unique-character-in-a-string/

Problem:
String mein pehla non-repeating character ka index return karo.
Agar koi nahi hai to -1 return karo.

Input: s = "leetcode"
Output: 0 → 'l' is first unique

Input: s = "loveleetcode"
Output: 2 → 'v' is first unique

Input: s = "aabb"
Output: -1
"""

# ============================================
# APPROACH: Two-pass frequency count
# Time: O(n), Space: O(1) — max 26 chars
# ============================================

"""
Idea:
Pass 1: Har character ki frequency count karo
Pass 2: Pehla character dhundo jiska freq == 1

"leetcode"
freq: l=1, e=3, t=1, c=1, o=1, d=1

Pass 2:
l → freq=1 → return index 0!
"""

def first_uniq_char(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i

    return -1

# ============================================
# APPROACH 2: Using frequency array
# Time: O(n), Space: O(1)
# ============================================

def first_uniq_char_v2(s):
    freq = [0] * 26
    for ch in s:
        freq[ord(ch) - ord('a')] += 1

    for i, ch in enumerate(s):
        if freq[ord(ch) - ord('a')] == 1:
            return i

    return -1

# ============================================
# TEST
# ============================================

print("--- First Unique Character ---")
test_cases = [
    ("leetcode", 0),
    ("loveleetcode", 2),
    ("aabb", -1),
    ("z", 0),
    ("aadadaad", -1),
]

for s, expected in test_cases:
    r1 = first_uniq_char(s)
    r2 = first_uniq_char_v2(s)
    status = "✓" if r1 == expected else "✗"
    print(f"{status} '{s}' → {r1} (dict), {r2} (array), expected: {expected}")
