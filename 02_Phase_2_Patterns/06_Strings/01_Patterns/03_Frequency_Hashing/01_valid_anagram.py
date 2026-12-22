"""
Valid Anagram
LeetCode 242 — https://leetcode.com/problems/valid-anagram/

Problem:
Do strings anagram hain ya nahi check karo.
Anagram = same characters, same frequency, different order.

Input: s = "anagram", t = "nagaram"
Output: True

Input: s = "rat", t = "car"
Output: False
"""

# ============================================
# APPROACH 1: Frequency Array
# Time: O(n), Space: O(1)
# ============================================

def is_anagram_freq(s, t):
    if len(s) != len(t):
        return False

    freq = [0] * 26
    for ch in s:
        freq[ord(ch) - ord('a')] += 1
    for ch in t:
        freq[ord(ch) - ord('a')] -= 1

    return all(f == 0 for f in freq)

# ============================================
# APPROACH 2: Sorting
# Time: O(n log n), Space: O(n)
# ============================================

def is_anagram_sort(s, t):
    return sorted(s) == sorted(t)

# ============================================
# APPROACH 3: Counter
# Time: O(n), Space: O(n)
# ============================================

from collections import Counter

def is_anagram_counter(s, t):
    return Counter(s) == Counter(t)

# ============================================
# TEST
# ============================================

print("--- Valid Anagram ---")
test_cases = [
    ("anagram", "nagaram", True),
    ("rat", "car", False),
    ("listen", "silent", True),
    ("hello", "world", False),
    ("ab", "a", False),
]

for s, t, expected in test_cases:
    r1 = is_anagram_freq(s, t)
    r2 = is_anagram_sort(s, t)
    r3 = is_anagram_counter(s, t)
    status = "✓" if r1 == expected else "✗"
    print(f"{status} '{s}' & '{t}' → freq:{r1}, sort:{r2}, counter:{r3}")
