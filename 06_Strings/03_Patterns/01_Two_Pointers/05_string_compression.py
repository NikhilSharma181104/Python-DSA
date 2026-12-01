"""
String Compression using Two Pointers
LeetCode 443 — https://leetcode.com/problems/string-compression/

Problem:
Character array ko in-place compress karo.
Consecutive same characters → char + count
Count = 1 ho to sirf char likhna hai.

Input:  ["a","a","b","b","c","c","c"]
Output: 6, array = ["a","2","b","2","c","3"]

Input:  ["a"]
Output: 1, array = ["a"]

Input:  ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
Output: 4, array = ["a","b","1","2"]
"""

# ============================================
# APPROACH: Two Pointers — read & write
# Time: O(n), Space: O(1)
# ============================================

"""
Idea:
- read pointer (i): array traverse karo
- write pointer: compressed result likho

["a","a","b","b","c","c","c"]
  ↑
  i=0, ch='a'

Count consecutive 'a': i moves to 2, count=2
Write: chars[write]='a', write=1
Count > 1: write '2', write=2

Count consecutive 'b': i moves to 4, count=2
Write: chars[write]='b', write=3
Count > 1: write '2', write=4

Count consecutive 'c': i moves to 7, count=3
Write: chars[write]='c', write=5
Count > 1: write '3', write=6

Return write=6
Array[:6] = ['a','2','b','2','c','3']
"""

def compress(chars):
    write = 0   # write position
    i = 0       # read position

    while i < len(chars):
        ch = chars[i]
        count = 0

        # Count consecutive same characters
        while i < len(chars) and chars[i] == ch:
            i += 1
            count += 1

        # Write the character
        chars[write] = ch
        write += 1

        # Write count only if > 1
        if count > 1:
            for digit in str(count):
                chars[write] = digit
                write += 1

    return write

# ============================================
# TEST
# ============================================

print("--- String Compression ---")

chars = ["a","a","b","b","c","c","c"]
length = compress(chars)
print(f"Input: ['a','a','b','b','c','c','c']")
print(f"Output length: {length}, array: {chars[:length]}")
# 6, ['a','2','b','2','c','3']

print()
chars2 = ["a"]
length2 = compress(chars2)
print(f"Input: ['a']")
print(f"Output length: {length2}, array: {chars2[:length2]}")
# 1, ['a']

print()
chars3 = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
length3 = compress(chars3)
print(f"Input: ['a','b','b',...,'b'] (12 b's)")
print(f"Output length: {length3}, array: {chars3[:length3]}")
# 4, ['a','b','1','2']

print()
chars4 = ["a","a","a","a","a","a","a","a","a","a","a","a"]
length4 = compress(chars4)
print(f"Input: 12 a's")
print(f"Output length: {length4}, array: {chars4[:length4]}")
# 3, ['a','1','2']
