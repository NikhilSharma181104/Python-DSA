"""
Decode String
LeetCode 394 — https://leetcode.com/problems/decode-string/

Input:  "3[a]2[bc]"      → "aaabcbc"
Input:  "3[a2[c]]"       → "accaccacc"
Input:  "2[abc]3[cd]ef"  → "abcabccdcdcdef"

Approach: Two stacks — one for counts, one for strings

On digit → build number
On '[' → push current string and count onto stacks, reset
On ']' → pop count and string, repeat current string count times, append to saved
On letter → append to current string

Time: O(n * max_k) where max_k = max repeat count
Space: O(n)
"""

def decode_string(s):
    """
    count_stack: multipliers store karo
    str_stack: partial strings store karo

    Time: O(n * k), Space: O(n)
    """
    count_stack = []
    str_stack = []
    current_str = ""
    current_num = 0

    for ch in s:
        if ch.isdigit():
            current_num = current_num * 10 + int(ch)   # multi-digit support
        elif ch == '[':
            count_stack.append(current_num)
            str_stack.append(current_str)
            current_num = 0
            current_str = ""
        elif ch == ']':
            repeat = count_stack.pop()
            prev_str = str_stack.pop()
            current_str = prev_str + current_str * repeat
        else:
            current_str += ch

    return current_str

print("--- Decode String ---")
print(decode_string("3[a]2[bc]"))      # aaabcbc
print(decode_string("3[a2[c]]"))       # accaccacc
print(decode_string("2[abc]3[cd]ef"))  # abcabccdcdcdef
print(decode_string("10[a]"))          # aaaaaaaaaa
print(decode_string("abc"))            # abc
