# Recursion Basics

## Files in This Section

| File                           | Topic                                      |
| ------------------------------ | ------------------------------------------ |
| `01_what_is_recursion.py`      | Call stack, base case, recursive case      |
| `02_types_of_recursion.py`     | Linear, Tail, Head, Tree, Mutual recursion |
| `03_recursion_vs_iteration.py` | Trade-offs, when to use which              |

---

## 1. What is Recursion?

A function that calls **itself** to solve a smaller version of the same problem.

```
factorial(4)
  └── 4 * factorial(3)
            └── 3 * factorial(2)
                      └── 2 * factorial(1)
                                └── 1  ← base case
```

Every recursive solution needs:

1. **Base case** — the stopping condition (no more calls)
2. **Recursive case** — the function calling itself with a smaller input

---

## 2. How the Call Stack Works

```python
def factorial(n):
    if n == 1:          # base case
        return 1
    return n * factorial(n - 1)   # recursive case
```

Call stack for `factorial(4)`:

```
PUSH factorial(4)   →  waiting: 4 * ?
PUSH factorial(3)   →  waiting: 3 * ?
PUSH factorial(2)   →  waiting: 2 * ?
PUSH factorial(1)   →  returns 1
POP  factorial(2)   →  returns 2 * 1 = 2
POP  factorial(3)   →  returns 3 * 2 = 6
POP  factorial(4)   →  returns 4 * 6 = 24
```

- Each call is pushed onto the stack
- Execution resumes from where it paused once the inner call returns
- Stack overflow occurs if base case is never hit

---

## 3. Types of Recursion

| Type   | Description                           | Example               |
| ------ | ------------------------------------- | --------------------- |
| Linear | One recursive call per function call  | factorial, sum        |
| Tail   | Recursive call is the LAST operation  | tail factorial        |
| Head   | Recursive call is the FIRST operation | head print            |
| Tree   | Two or more recursive calls           | fibonacci, merge sort |
| Mutual | f() calls g(), g() calls f()          | is_even / is_odd      |

---

## 4. Recursion vs Iteration

| Aspect      | Recursion                           | Iteration                |
| ----------- | ----------------------------------- | ------------------------ |
| Readability | Cleaner for tree/graph/D&C          | Cleaner for simple loops |
| Stack usage | O(depth) call stack                 | O(1) usually             |
| Risk        | Stack overflow if depth > ~1000     | None                     |
| Speed       | Slightly slower (function overhead) | Faster                   |
| When to use | Trees, backtracking, D&C            | Linear, simple counting  |

---

## 5. Recurrence Relations & Time Complexity

| Pattern                       | Recurrence            | Complexity |
| ----------------------------- | --------------------- | ---------- |
| Linear (factorial)            | T(n) = T(n-1) + O(1)  | O(n)       |
| Binary (fibonacci naive)      | T(n) = 2T(n-1) + O(1) | O(2ⁿ)      |
| Divide & Conquer (merge sort) | T(n) = 2T(n/2) + O(n) | O(n log n) |
| Binary search                 | T(n) = T(n/2) + O(1)  | O(log n)   |
