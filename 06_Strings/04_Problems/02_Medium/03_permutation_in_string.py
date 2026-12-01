"""
Permutation in String
LeetCode 567 — https://leetcode.com/problems/permutation-in-string/

Problem:
s1 ki koi permutation s2 mein hai ya nahi.

Input: s1 = "ab", s2 = "eidbaooo"
Output: True

Input: s1 = "ab", s2 = "eidboaoo"
Output: False
"""

def check_inclusion(s1, s2):
    """
    Fixed Sliding Window + Frequency Array
    Time: O(n), Space: O(1)
    """
    if len(s1) > len(s2):
        return False

    freq1 = [0] * 26
    freq2 = [0] * 26

    for ch in s1:
        freq1[ord(ch) - ord('a')] += 1

    for i in range(len(s1)):
        freq2[ord(s2[i]) - ord('a')] += 1

    if freq1 == freq2:
        return True

    for i in range(len(s1), len(s2)):
        freq2[ord(s2[i]) - ord('a')] += 1
        freq2[ord(s2[i - len(s1)]) - ord('a')] -= 1
        if freq1 == freq2:
            return True

    return False

print("--- Permutation in String ---")
print(check_inclusion("ab", "eidbaooo"))  # True
print(check_inclusion("ab", "eidboaoo"))  # False
print(check_inclusion("adc", "dcda"))     # True
