# Array Basics

## Files in This Section

| File                       | Topic                                                     |
| -------------------------- | --------------------------------------------------------- |
| `01_what_is_array.py`      | What is an array, indexing, fixed vs dynamic, properties  |
| `02_insert.py`             | append, insert, extend — with problems                    |
| `03_delete.py`             | remove, pop, del, clear — with problems                   |
| `04_access_update.py`      | Access, update, sort, reverse — with problems             |
| `05_slicing.py`            | arr[start:end:step], negative index, shallow vs deep copy |
| `06_list_comprehension.py` | List comprehension syntax, filter, nested, flatten        |
| `07_enumerate.py`          | enumerate() for index+value iteration                     |
| `08_zip.py`                | zip() for parallel iteration, unzip, dict creation        |

---

## 1. What is an Array? (`01_what_is_array.py`)

Array ek data structure hai jo similar type ke elements ko continuous memory mein store karta hai.

- Index 0 se start hota hai
- Direct access = O(1)
- Negative indexing supported (`-1` = last element)

```
Index:    0    1    2    3    4
Value:   [10] [20] [30] [40] [50]
```

**Fixed vs Dynamic:**

| Type    | Module            | Size                | Use                       |
| ------- | ----------------- | ------------------- | ------------------------- |
| Fixed   | `array` module    | Fixed               | Memory efficient, C-style |
| Dynamic | `list` (built-in) | Grows automatically | DSA mein yahi use karo    |

**Array Properties:**

```python
arr = [5, 2, 8, 1, 9, 3]
len(arr)        # O(1)
max/min/sum     # O(n)
arr.count(x)    # O(n)
arr.index(x)    # O(n)
x in arr        # O(n)
```

---

## 2. Insert Operations (`02_insert.py`)

```python
arr.append(60)          # O(1) - end mein add
arr.insert(2, 25)       # O(n) - specific index pe
arr.extend([70, 80])    # O(k) - multiple elements
arr2 + [4, 5]           # O(n+m) - new array banata hai
```

---

## 3. Delete Operations (`03_delete.py`)

```python
arr.remove(30)   # O(n) - first occurrence remove
arr.pop()        # O(1) - last element remove (fast)
arr.pop(1)       # O(n) - index se remove
del arr[2]       # O(n) - index delete
arr.clear()      # O(1) - sab clear
```

---

## 4. Access & Update (`04_access_update.py`)

```python
arr[0]           # O(1) - access
arr[2] = 99      # O(1) - update
arr.sort()                # O(n log n) - in-place ascending
arr.sort(reverse=True)    # O(n log n) - descending
arr.reverse()             # O(n) - in-place reverse
sorted(arr)               # O(n log n) - new array
```

---

## 5. Slicing (`05_slicing.py`)

Syntax: `arr[start:end:step]` — start inclusive, end exclusive

```python
arr[2:5]     # index 2 to 4
arr[:4]      # first 4 elements
arr[5:]      # index 5 to end
arr[::2]     # every 2nd element
arr[::-1]    # reverse
arr[-3:]     # last 3 elements
```

- Slicing creates a **shallow copy** (new list, but nested objects are shared)
- Use `copy.deepcopy()` for nested lists

---

## 6. List Comprehension (`06_list_comprehension.py`)

Syntax: `[expression for item in iterable if condition]`

```python
squares = [x**2 for x in range(1, 6)]
evens   = [x for x in nums if x % 2 == 0]
upper   = [w.upper() for w in words if len(w) > 3]

# 2D matrix
matrix = [[i*3+j+1 for j in range(3)] for i in range(3)]

# Flatten
flat = [val for row in matrix for val in row]
```

Time: O(n) | Space: O(n)

---

## 7. enumerate() (`07_enumerate.py`)

Index aur value ek saath loop mein lene ka clean way.

```python
for i, val in enumerate(arr):          # 0-indexed
    ...

for i, val in enumerate(arr, start=1): # 1-indexed
    ...
```

Time: O(n) | Space: O(1)

---

## 8. zip() (`08_zip.py`)

Multiple arrays ko parallel iterate karo.

```python
for name, score in zip(names, scores):
    ...

dict(zip(names, scores))   # dict banana
list(zip(names, scores))   # list of tuples

# Unzip
nums, letters = zip(*zipped)
```

- Stops at the **shortest** iterable
- Time: O(min(n, m)) | Space: O(1)

---

## Time Complexity Summary

| Operation          | Time           |
| ------------------ | -------------- |
| Access by index    | O(1)           |
| Update by index    | O(1)           |
| append()           | O(1) amortized |
| pop() from end     | O(1)           |
| insert(i, x)       | O(n)           |
| pop(i) / remove(x) | O(n)           |
| Search (in)        | O(n)           |
| sort()             | O(n log n)     |
| Slice of size k    | O(k)           |
| len()              | O(1)           |

---

## Problems Covered

Each file has 2 practice problems with solutions:

- `02_insert.py` — build_array, insert_sorted
- `03_delete.py` — remove_all, remove_duplicates
- `04_access_update.py` — second_largest, replace_with_greatest
- `05_slicing.py` — rotate_right, is_palindrome
- `06_list_comprehension.py` — absolute_values, filter_palindromes
- `07_enumerate.py` — first_greater, fixed_points
- `08_zip.py` — element_sum, is_anagram
