# String Traversal

## Files in This Section

| File                               | Topic                                  |
| ---------------------------------- | -------------------------------------- |
| `01_linear_traversal.py`           | Left to right, character by character  |
| `02_linear_traversal_examples.py`  | Common problems using linear traversal |
| `03_reverse_traversal.py`          | Right to left traversal                |
| `04_reverse_traversal_examples.py` | Palindrome, reverse string problems    |
| `05_two_pointer_traversal.py`      | Both ends simultaneously               |
| `06_two_pointer_examples.py`       | Valid palindrome, reverse vowels       |

---

## Why String Traversal?

String traversal = array traversal ka same concept, but characters pe.

Almost every string problem requires traversal in some form:

- Count characters
- Find patterns
- Compare characters
- Build new strings

---

## Types of String Traversal

### 1. Linear (Left → Right)

```
s = "hello"
     ↓↓↓↓↓
     h e l l o
```

- Most common
- Used for: counting, searching, building result

### 2. Reverse (Right → Left)

```
s = "hello"
         ↑↑↑↑↑
     h e l l o
```

- Used for: palindrome check, reverse operations

### 3. Two Pointer (Both ends → Middle)

```
s = "racecar"
     ↑     ↑
     l     r
```

- Used for: palindrome validation, matching pairs

---

## Time & Space Complexity

| Traversal Type | Time | Space |
| -------------- | ---- | ----- |
| Linear         | O(n) | O(1)  |
| Reverse        | O(n) | O(1)  |
| Two Pointer    | O(n) | O(1)  |
