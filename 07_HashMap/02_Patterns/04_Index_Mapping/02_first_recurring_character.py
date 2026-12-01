"""
First Recurring Character
Array/String mein pehla character dhundo jo dobara aaya ho.

Input: arr = [2, 5, 1, 2, 3, 5, 1, 2, 4]
Output: 2 → pehla recurring element

Input: arr = [2, 3, 4, 5]
Output: None → koi recurring nahi
"""

# ============================================
# APPROACH: HashSet — first seen track karo
# Time: O(n), Space: O(n)
# ============================================

"""
Idea:
- seen set mein elements add karte jao
- Jab koi element already seen mein ho → woh pehla recurring hai!

arr = [2, 5, 1, 2, 3, 5, 1, 2, 4]

i=0: 2 not in seen → seen={2}
i=1: 5 not in seen → seen={2,5}
i=2: 1 not in seen → seen={2,5,1}
i=3: 2 in seen! → return 2 ✓
"""

def first_recurring_character(arr):
    seen = set()
    for num in arr:
        if num in seen:
            return num
        seen.add(num)
    return None

# ============================================
# VARIATION: First recurring with index
# ============================================

def first_recurring_with_index(arr):
    """
    Return (value, first_index, second_index)
    """
    first_seen = {}   # {value: first_index}
    for i, num in enumerate(arr):
        if num in first_seen:
            return (num, first_seen[num], i)
        first_seen[num] = i
    return None

# ============================================
# VARIATION: String version
# ============================================

def first_recurring_char_string(s):
    """
    Input: s = "abcabc"
    Output: 'a'
    """
    seen = set()
    for ch in s:
        if ch in seen:
            return ch
        seen.add(ch)
    return ''

# ============================================
# TEST
# ============================================

print("--- First Recurring Character ---")
print(first_recurring_character([2, 5, 1, 2, 3, 5, 1, 2, 4]))  # 2
print(first_recurring_character([2, 3, 4, 5]))                   # None
print(first_recurring_character([1, 1, 2, 3]))                   # 1

print("\n--- With Index ---")
print(first_recurring_with_index([2, 5, 1, 2, 3, 5]))  # (2, 0, 3)
print(first_recurring_with_index([2, 3, 4, 5]))         # None

print("\n--- String Version ---")
print(first_recurring_char_string("abcabc"))   # 'a'
print(first_recurring_char_string("abcdef"))   # ''
print(first_recurring_char_string("aabbcc"))   # 'a'
