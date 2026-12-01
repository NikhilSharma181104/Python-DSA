# HashMap Basics

## Files in This Section

| File                       | Topic                                             |
| -------------------------- | ------------------------------------------------- |
| `01_what_is_hashmap.py`    | What is HashMap, internal working, dict vs set    |
| `02_hashmap_operations.py` | CRUD — create, read, update, delete               |
| `03_hashset_operations.py` | Set operations — add, remove, union, intersection |
| `04_builtin_tools.py`      | Counter, defaultdict, OrderedDict                 |

---

## 1. What is a HashMap?

HashMap ek data structure hai jo **key-value pairs** store karta hai.

```
Key     →   Value
"name"  →   "Raj"
"age"   →   20
42      →   "answer"
```

- Key se value O(1) mein milti hai
- Key unique hoti hai
- Value duplicate ho sakti hai

---

## 2. How it Works Internally?

```
key → hash function → index → value stored at that index

"raj" → hash("raj") → 5 → arr[5] = 95
```

- Hash function key ko ek number (index) mein convert karta hai
- Collision: do keys ka same index → chaining ya open addressing se handle

---

## 3. Python Tools

| Tool          | Use Case                              | Import                                |
| ------------- | ------------------------------------- | ------------------------------------- |
| `dict`        | General key-value store               | built-in                              |
| `set`         | Unique elements, fast membership      | built-in                              |
| `Counter`     | Frequency counting                    | `from collections import Counter`     |
| `defaultdict` | dict with default value (no KeyError) | `from collections import defaultdict` |
| `OrderedDict` | Insertion order guaranteed            | `from collections import OrderedDict` |

---

## Time Complexity

| Operation | Average | Worst Case |
| --------- | ------- | ---------- |
| Insert    | O(1)    | O(n)       |
| Search    | O(1)    | O(n)       |
| Delete    | O(1)    | O(n)       |
| Iterate   | O(n)    | O(n)       |

Worst case = hash collisions (rare in practice)

---

## Space Complexity

O(n) — n key-value pairs store karne ke liye
