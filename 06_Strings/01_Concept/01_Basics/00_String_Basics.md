# String Basics

## Files in This Section

| File                      | Topic                                                        |
| ------------------------- | ------------------------------------------------------------ |
| `01_what_is_string.py`    | What is a string, indexing, immutability, memory             |
| `02_string_operations.py` | Concatenation, repetition, membership, length                |
| `03_string_methods.py`    | upper, lower, strip, split, join, replace, find, count, etc. |
| `04_string_formatting.py` | f-strings, format(), % formatting                            |
| `05_string_slicing.py`    | Slicing, reversing, step-based access                        |
| `06_string_traversal.py`  | Character-by-character traversal, enumerate, zip             |
| `07_string_conversion.py` | ord(), chr(), int↔str, list↔str conversions                  |

---

## 1. What is a String? (`01_what_is_string.py`)

String ek sequence of characters hai jo memory mein store hoti hai.

- Index 0 se start hota hai
- **Immutable** — ek baar banane ke baad change nahi ho sakti
- Negative indexing supported (`-1` = last character)

```
Index:    0    1    2    3    4
Value:   'H'  'e'  'l'  'l'  'o'
```

**Key Properties:**

- Immutable (list se alag)
- Iterable (loop kar sakte ho)
- Ordered (sequence maintain hoti hai)
- Hashable (dictionary key ban sakti hai)

---

## 2. String Operations (`02_string_operations.py`)

```python
s1 + s2          # Concatenation — O(n+m)
s * 3            # Repetition — O(n*k)
'a' in s         # Membership — O(n)
len(s)           # Length — O(1)
s[i]             # Access by index — O(1)
```

---

## 3. String Methods (`03_string_methods.py`)

```python
s.upper()        # Uppercase
s.lower()        # Lowercase
s.strip()        # Remove leading/trailing spaces
s.split(',')     # Split into list
','.join(lst)    # Join list into string
s.replace(a, b)  # Replace all occurrences
s.find(sub)      # First index of substring (-1 if not found)
s.count(sub)     # Count occurrences
s.startswith(x)  # Boolean check
s.endswith(x)    # Boolean check
s.isalpha()      # All alphabets?
s.isdigit()      # All digits?
s.isalnum()      # All alphanumeric?
s.isspace()      # All whitespace?
```

---

## 4. String Formatting (`04_string_formatting.py`)

```python
name = "Raj"
age = 20

# f-string (recommended)
f"Name: {name}, Age: {age}"

# format()
"Name: {}, Age: {}".format(name, age)

# % formatting (old style)
"Name: %s, Age: %d" % (name, age)
```

---

## 5. Slicing (`05_string_slicing.py`)

Syntax: `s[start:end:step]` — start inclusive, end exclusive

```python
s[2:5]     # index 2 to 4
s[:4]      # first 4 characters
s[5:]      # index 5 to end
s[::2]     # every 2nd character
s[::-1]    # reverse string
s[-3:]     # last 3 characters
```

---

## 6. Traversal (`06_string_traversal.py`)

```python
for ch in s:              # character by character
    ...

for i, ch in enumerate(s):  # index + character
    ...

for c1, c2 in zip(s1, s2):  # two strings parallel
    ...
```

---

## 7. Conversions (`07_string_conversion.py`)

```python
ord('A')        # 65 — character to ASCII
chr(65)         # 'A' — ASCII to character
int("123")      # 123 — string to int
str(123)        # "123" — int to string
list("hello")   # ['h','e','l','l','o']
''.join(lst)    # list to string
```

---

## Time Complexity Summary

| Operation         | Time   |
| ----------------- | ------ |
| Access by index   | O(1)   |
| Length (len)      | O(1)   |
| Concatenation (+) | O(n+m) |
| Membership (in)   | O(n)   |
| Slicing of size k | O(k)   |
| split / join      | O(n)   |
| find / count      | O(n)   |
| replace           | O(n)   |
| upper / lower     | O(n)   |

---

## Problems Covered

Each file has 2 practice problems with solutions:

- `02_string_operations.py` — count_vowels, is_palindrome
- `03_string_methods.py` — title_case_words, remove_duplicates_preserve_order
- `04_string_formatting.py` — format_student_report, build_table
- `05_string_slicing.py` — reverse_words, check_rotation
- `06_string_traversal.py` — first_non_repeating, count_each_char
- `07_string_conversion.py` — caesar_cipher, digit_sum_of_string
