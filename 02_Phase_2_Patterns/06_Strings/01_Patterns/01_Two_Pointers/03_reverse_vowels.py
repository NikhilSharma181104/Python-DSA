"""
Reverse Vowels of a String
LeetCode 345 — https://leetcode.com/problems/reverse-vowels-of-a-string/

Problem:
String ke sirf vowels ko reverse karo, consonants same jagah rahenge.

Input: s = "hello"
Output: "holle"

Input: s = "leetcode"
Output: "leotcede"
"""

# ============================================
# APPROACH: Two Pointers
# Time: O(n), Space: O(n) — list banani padti hai
# ============================================

"""
Idea:
- l = left, r = right
- Dono pointers vowel pe aane tak skip karo
- Vowels swap karo
- Move inward

"h e l l o"
 ↑       ↑
 l       r

l=0: 'h' not vowel → l++
l=1: 'e' is vowel → stop
r=4: 'o' is vowel → stop
swap → "h o l l e"
l++, r--

l=2: 'l' not vowel → l++
l=3: 'l' not vowel → l++
l=4: l >= r → stop

Result: "holle"
"""

def reverse_vowels(s):
    vowels = set('aeiouAEIOU')
    lst = list(s)
    l, r = 0, len(lst) - 1

    while l < r:
        while l < r and lst[l] not in vowels:
            l += 1
        while l < r and lst[r] not in vowels:
            r -= 1
        if l < r:
            lst[l], lst[r] = lst[r], lst[l]
            l += 1
            r -= 1

    return ''.join(lst)

# ============================================
# TEST
# ============================================

print("--- Reverse Vowels ---")
print(reverse_vowels("hello"))     # holle
print(reverse_vowels("leetcode"))  # leotcede
print(reverse_vowels("aeiou"))     # uoiea
print(reverse_vowels("bcdfg"))     # bcdfg (no vowels)
