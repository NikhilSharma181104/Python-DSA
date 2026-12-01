"""
String Formatting
f-strings, format(), % formatting — output banane ke tarike

Time: O(n) — string length ke proportional
"""

name = "Raj"
age = 20
marks = 95.5

# ============================================
# F-STRINGS (Recommended — Python 3.6+)
# ============================================

print("--- f-strings ---")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Marks: {marks}")

# Expressions inside f-strings
print(f"Next year age: {age + 1}")
print(f"Marks in percentage: {marks:.1f}%")   # 1 decimal place
print(f"Name uppercase: {name.upper()}")

# Padding and alignment
print(f"{'Left':<10}|")    # Left align, width 10
print(f"{'Right':>10}|")   # Right align, width 10
print(f"{'Center':^10}|")  # Center align, width 10

# Number formatting
pi = 3.14159
print(f"Pi (2 decimal): {pi:.2f}")
big_num = 1000000
print(f"Big number: {big_num:,}")   # 1,000,000

import locale
# Set the locale to India
# Note: 'en_IN' works on Windows. On Mac/Linux, you might need 'en_IN.UTF-8'
locale.setlocale(locale.LC_ALL, 'en_IN')
big_num = 1000000
formatted_num = locale.format_string("%d", big_num, grouping=True)
print(f"Big number: {formatted_num}")  # Output: 10,00,000

# ============================================
# .format() METHOD
# ============================================

print("\n--- .format() ---")
print("Name: {}, Age: {}".format(name, age))
print("Name: {0}, Age: {1}, Name again: {0}".format(name, age))  # positional
print("Name: {n}, Age: {a}".format(n=name, a=age))               # keyword

# ============================================
# % FORMATTING (Old style — still seen in old code)
# ============================================

print("\n--- % formatting ---")
print("Name: %s" % name)
print("Age: %d" % age)
print("Marks: %.1f" % marks)
print("Name: %s, Age: %d, Marks: %.1f" % (name, age, marks))

# ============================================
# USEFUL FORMATTING TRICKS FOR DSA
# ============================================

print("\n--- DSA Useful Tricks ---")

# Print separator line
print("-" * 40)

# Print array nicely
arr = [1, 2, 3, 4, 5]
print("Array:", arr)
print("Array elements:", ' '.join(map(str, arr)))
print("Array elements:", *arr) # Unpacking list (Python 3.5+)

# Print with index
for i, val in enumerate(arr):
    print(f"  arr[{i}] = {val}")

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): Student report format karo
# Input: name="Raj", marks=[85, 92, 78]
# Output: "Raj | Total: 255 | Average: 85.00 | Grade: B"
def format_student_report(name, marks):
    total = sum(marks)
    avg = total / len(marks)
    grade = 'A' if avg >= 90 else 'B' if avg >= 75 else 'C'
    return f"{name} | Total: {total} | Average: {avg:.2f} | Grade: {grade}"

# --- Test ---
print("\n--- Problems ---")
print(format_student_report("Raj", [85, 92, 78]))

# Problem 2 (Easy): Table format mein print karo
# Input: students = [("Raj", 85), ("Priya", 92), ("Amit", 78)]
# Output:
# Name       | Marks
# -----------|------
# Raj        | 85
# Priya      | 92
# Amit       | 78
def build_table(students):
    print(f"{'Name':<10} | {'Marks'}")
    print("-" * 10 + "-+-" + "-" * 5)
    for name, marks in students:
        print(f"{name:<10} | {marks}")

# --- Test ---
print()
build_table([("Raj", 85), ("Priya", 92), ("Amit", 78)])
