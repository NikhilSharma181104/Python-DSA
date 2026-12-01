"""
String Compression
LeetCode 443 — https://leetcode.com/problems/string-compression/

Problem:
Character array ko in-place compress karo.
Consecutive same characters ko char + count se replace karo.
Count 1 ho to sirf char likhna hai.

Input: chars = ["a","a","b","b","c","c","c"]
Output: 6, chars = ["a","2","b","2","c","3"]

Input: chars = ["a"]
Output: 1, chars = ["a"]

Input: chars = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
Output: 4, chars = ["a","b","1","2"]
"""

def compress(chars):
    """
    Two Pointers — read pointer aur write pointer
    Time: O(n), Space: O(1)
    """
    write = 0   # write position
    i = 0       # read position

    while i < len(chars):
        ch = chars[i]
        count = 0

        # Count consecutive same characters
        while i < len(chars) and chars[i] == ch:
            i += 1
            count += 1

        # Write character
        chars[write] = ch
        write += 1

        # Write count (only if > 1)
        if count > 1:
            for digit in str(count):
                chars[write] = digit
                write += 1

    return write

print("--- String Compression ---")
chars = ["a", "a", "b", "b", "c", "c", "c"]
length = compress(chars)
print(f"Length: {length}, chars: {chars[:length]}")  # 6, ['a','2','b','2','c','3']

chars2 = ["a"]
length2 = compress(chars2)
print(f"Length: {length2}, chars: {chars2[:length2]}")  # 1, ['a']

chars3 = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
length3 = compress(chars3)
print(f"Length: {length3}, chars: {chars3[:length3]}")  # 4, ['a','b','1','2']
