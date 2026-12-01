"""
String Linear Traversal
Left se right, ek ek character visit karo

Time: O(n)
Space: O(1) — result ke alawa
"""

# ============================================
# METHOD 1: Direct for loop
# ============================================

s = "Hello World"
print("--- Direct for loop ---")
for ch in s:
    print(ch, end=' ')
print()

# ============================================
# METHOD 2: Index-based
# ============================================

print("\n--- Index-based ---")
for i in range(len(s)):
    print(f"s[{i}] = '{s[i]}'")

# ============================================
# METHOD 3: enumerate (index + char)
# ============================================

print("\n--- enumerate ---")
for i, ch in enumerate(s):
    print(f"[{i}] = '{ch}'")

# ============================================
# COMMON OPERATIONS DURING TRAVERSAL
# ============================================

s = "Hello World"

# Count specific character
count_l = sum(1 for ch in s if ch == 'l')
print("\nCount of 'l':", count_l)  # 3

# Collect all uppercase letters
uppers = [ch for ch in s if ch.isupper()]
print("Uppercase chars:", uppers)  # ['H', 'W']

# Build new string (filter spaces)
no_spaces = ''.join(ch for ch in s if ch != ' ')
print("No spaces:", no_spaces)  # HelloWorld

# ============================================
# TEMPLATE: Linear Traversal
# ============================================

"""
TEMPLATE:
---------
result = []  # ya counter = 0

for i, ch in enumerate(s):
    # process ch
    # use i if index needed
    pass

return ''.join(result)  # ya return counter
"""
