"""
Permutation in String
LeetCode 567 — https://leetcode.com/problems/permutation-in-string/

Problem:
Check karo ki s1 ki koi permutation s2 mein substring ke roop mein hai ya nahi.

Input: s1 = "ab", s2 = "eidbaooo"
Output: True → "ba" is a permutation of "ab"

Input: s1 = "ab", s2 = "eidboaoo"
Output: False
"""

# ============================================
# APPROACH: Fixed Size Sliding Window + Frequency
# Time: O(n), Space: O(1) — only 26 chars
# ============================================

"""
Idea:
- s1 ki frequency count karo
- s2 pe s1 ke size ka fixed window slide karo
- Har window ki frequency s1 se match karo
- Match mila → True

s1 = "ab" → freq = {a:1, b:1}
s2 = "eidbaooo"

Window size = 2
Window "ei" → {e:1, i:1} ≠ {a:1, b:1}
Window "id" → {i:1, d:1} ≠
Window "db" → {d:1, b:1} ≠
Window "ba" → {b:1, a:1} = {a:1, b:1} → MATCH!
"""

def check_inclusion(s1, s2):
    if len(s1) > len(s2):
        return False

    # Frequency arrays (26 lowercase letters)
    freq1 = [0] * 26
    freq2 = [0] * 26

    # s1 ki frequency
    for ch in s1:
        freq1[ord(ch) - ord('a')] += 1

    # First window of size len(s1)
    for i in range(len(s1)):
        freq2[ord(s2[i]) - ord('a')] += 1

    if freq1 == freq2:
        return True

    # Slide the window
    for i in range(len(s1), len(s2)):
        # Add new character (right)
        freq2[ord(s2[i]) - ord('a')] += 1
        # Remove old character (left)
        freq2[ord(s2[i - len(s1)]) - ord('a')] -= 1

        if freq1 == freq2:
            return True

    return False

# ============================================
# TEST
# ============================================

print("--- Permutation in String ---")
print(check_inclusion("ab", "eidbaooo"))   # True
print(check_inclusion("ab", "eidboaoo"))   # False
print(check_inclusion("adc", "dcda"))      # True
print(check_inclusion("abc", "bbbca"))     # False
