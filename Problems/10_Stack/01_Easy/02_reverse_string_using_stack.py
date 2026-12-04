"""
Reverse String Using Stack
Classic problem — stack ki LIFO property se reverse karo.

Input:  ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]

Time: O(n), Space: O(n)
"""

def reverse_string(s):
    """Stack use karke in-place reverse karo."""
    stack = list(s)   # stack mein push
    for i in range(len(s)):
        s[i] = stack.pop()   # LIFO — reverse order
    return s

# Without extra space (two pointer) — more efficient
def reverse_string_two_pointer(s):
    l, r = 0, len(s) - 1
    while l < r:
        s[l], s[r] = s[r], s[l]
        l += 1
        r -= 1
    return s

print("--- Reverse String Using Stack ---")
print(reverse_string(["h","e","l","l","o"]))   # ['o','l','l','e','h']
print(reverse_string(["H","a","n","n","a","h"])) # ['h','a','n','n','a','H']

print("\n--- Two Pointer (optimal) ---")
print(reverse_string_two_pointer(["h","e","l","l","o"]))
