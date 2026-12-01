"""
Valid Palindrome
LeetCode 125 — https://leetcode.com/problems/valid-palindrome/

Problem:
String mein sirf alphanumeric characters consider karo,
uppercase ko lowercase maan lo.
Check karo ki string palindrome hai ya nahi.

Input: s = "A man, a plan, a canal: Panama"
Output: True

Input: s = "race a car"
Output: False
"""

# ============================================
# APPROACH: Two Pointers
# Time: O(n), Space: O(1)
# ============================================

"""
Idea:
- l = left pointer (start), r = right pointer (end)
- Non-alphanumeric characters skip karo
- s[l].lower() == s[r].lower() check karo
- Agar mismatch → False
- l >= r tak pahunche → True

"A man, a plan, a canal: Panama"
 ↑                             ↑
 l                             r

Step 1: s[l]='A', s[r]='a' → 'a'=='a' → match → l++, r--
Step 2: s[l]=' ' → skip → l++
Step 3: s[r]=':' → skip → r--
...continues...
"""

def is_palindrome(s):
    l, r = 0, len(s) - 1

    while l < r:
        # Left se non-alphanumeric skip karo
        while l < r and not s[l].isalnum():
            l += 1
        # Right se non-alphanumeric skip karo
        while l < r and not s[r].isalnum():
            r -= 1

        if s[l].lower() != s[r].lower():
            return False

        l += 1
        r -= 1

    return True

# ============================================
# TEST
# ============================================

print("--- Valid Palindrome ---")
print(is_palindrome("A man, a plan, a canal: Panama"))  # True
print(is_palindrome("race a car"))                      # False
print(is_palindrome(" "))                               # True
print(is_palindrome("Was it a car or a cat I saw"))     # True
print(is_palindrome("hello"))                           # False
