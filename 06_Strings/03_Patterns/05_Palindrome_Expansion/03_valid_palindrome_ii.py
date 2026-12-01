"""
Valid Palindrome II
LeetCode 680 — https://leetcode.com/problems/valid-palindrome-ii/

Input:  "aba"
Output: True

Input:  "abca"
Output: True  (remove 'c' → "aba")

Input:  "abc"
Output: False

Approach: Two Pointers + at most one skip
- Left aur right se start karo
- Mismatch mile to: ek baar skip karo (left ya right)
- Dono options try karo, koi bhi palindrome bane to True

Time: O(n)
Space: O(1)
"""

# ============================================
# HELPER: Check palindrome in range
# ============================================

def is_palindrome_range(s, l, r):
    while l < r:
        if s[l] != s[r]:
            return False
        l += 1
        r -= 1
    return True


# ============================================
# SOLUTION
# ============================================

def valid_palindrome(s):
    """
    Two pointer:
    - Match karo jab tak possible
    - Mismatch pe: skip left ya skip right
    - Dono mein se koi palindrome bane to True

    Time: O(n)
    Space: O(1)
    """
    l, r = 0, len(s) - 1

    while l < r:
        if s[l] != s[r]:
            # Try skipping left OR skipping right
            return (is_palindrome_range(s, l + 1, r) or
                    is_palindrome_range(s, l, r - 1))
        l += 1
        r -= 1

    return True   # already a palindrome


# ============================================
# TRACE
# ============================================

print("--- Trace: 'abca' ---")
s = "abca"
l, r = 0, len(s) - 1
while l < r:
    print(f"  l={l}('{s[l]}'), r={r}('{s[r]}')", end="")
    if s[l] != s[r]:
        print(f" → MISMATCH")
        skip_l = is_palindrome_range(s, l + 1, r)
        skip_r = is_palindrome_range(s, l, r - 1)
        print(f"  skip left  → '{s[l+1:r+1]}' palindrome? {skip_l}")
        print(f"  skip right → '{s[l:r]}' palindrome? {skip_r}")
        break
    else:
        print(f" → match")
    l += 1
    r -= 1


# ============================================
# TESTS
# ============================================

print("\n--- Valid Palindrome II ---")
print(valid_palindrome("aba"))      # True  (already palindrome)
print(valid_palindrome("abca"))     # True  (remove 'c')
print(valid_palindrome("abc"))      # False
print(valid_palindrome("deeee"))    # True  (remove first 'd')
print(valid_palindrome("aguokepatgbnvfqmgmlcupuufxoohdfpgjdmysgvhmvffcnqxjjxqncffvmhvgsmydgjpfdhooxfuupuculmgmqfvnbgtapekouga"))  # True
