"""
Isomorphic Strings
LeetCode 205 — https://leetcode.com/problems/isomorphic-strings/

Problem:
Do strings isomorphic hain ya nahi.
Isomorphic = s ke characters ko replace karke t ban sake,
aur ek character sirf ek hi character se map ho.

Input: s = "egg", t = "add"
Output: True → e→a, g→d

Input: s = "foo", t = "bar"
Output: False → o→a aur o→r (ek char do jagah map nahi ho sakta)

Input: s = "paper", t = "title"
Output: True → p→t, a→i, e→l, r→e
"""

# ============================================
# APPROACH: Two HashMaps (s→t and t→s)
# Time: O(n), Space: O(n)
# ============================================

"""
Idea:
- s_to_t: s ka char → t ka char mapping
- t_to_s: t ka char → s ka char mapping (reverse check)
- Dono maps consistent hone chahiye

"egg" → "add"
e→a, a→e ✓
g→d, d→g ✓
g→d (already mapped), d→g ✓
Result: True

"foo" → "bar"
f→b, b→f ✓
o→a, a→o ✓
o→r? But o is already mapped to 'a' → CONFLICT!
Result: False
"""

def is_isomorphic(s, t):
    if len(s) != len(t):
        return False

    s_to_t = {}
    t_to_s = {}

    for cs, ct in zip(s, t):
        if cs in s_to_t:
            if s_to_t[cs] != ct:
                return False
        else:
            s_to_t[cs] = ct

        if ct in t_to_s:
            if t_to_s[ct] != cs:
                return False
        else:
            t_to_s[ct] = cs

    return True

# ============================================
# TEST
# ============================================

print("--- Isomorphic Strings ---")
test_cases = [
    ("egg", "add", True),
    ("foo", "bar", False),
    ("paper", "title", True),
    ("ab", "aa", False),
    ("badc", "baba", False),
]

for s, t, expected in test_cases:
    result = is_isomorphic(s, t)
    status = "✓" if result == expected else "✗"
    print(f"{status} '{s}' & '{t}' → {result} (expected: {expected})")
