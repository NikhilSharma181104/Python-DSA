# Stack Basics

## Files in This Section

| File                            | Topic                              |
| ------------------------------- | ---------------------------------- |
| `01_what_is_stack.py`           | LIFO concept, Python list as stack |
| `02_stack_using_list.py`        | Full Stack class — array-based     |
| `03_stack_using_linked_list.py` | Stack class — linked list-based    |

---

## 1. What is a Stack?

Stack = **LIFO** — Last In, First Out.

```
Push sequence: 1, 2, 3, 4, 5

After all pushes:        Pop sequence:
  ┌───┐                    pop → 5  (last in, first out)
  │ 5 │  ← top             pop → 4
  │ 4 │                    pop → 3
  │ 3 │                    pop → 2
  │ 2 │                    pop → 1
  │ 1 │  ← bottom
  └───┘
```

---

## 2. Core Operations

| Operation    | What it does                         | Time |
| ------------ | ------------------------------------ | ---- |
| `push(x)`    | Top pe element daalo                 | O(1) |
| `pop()`      | Top element remove karke return karo | O(1) |
| `peek()`     | Top element dekho (remove nahi karo) | O(1) |
| `is_empty()` | Stack khaali hai?                    | O(1) |
| `size()`     | Total elements count                 | O(1) |

---

## 3. Python Implementation

```python
# Python list as stack — simplest approach
stack = []

stack.append(10)   # push 10  → [10]
stack.append(20)   # push 20  → [10, 20]
stack.append(30)   # push 30  → [10, 20, 30]

stack[-1]          # peek → 30 (top)
stack.pop()        # pop  → 30, stack = [10, 20]
len(stack)         # size → 2
not stack          # is_empty → False
```

---

## 4. Stack vs Queue

| Feature  | Stack (LIFO)        | Queue (FIFO)           |
| -------- | ------------------- | ---------------------- |
| Insert   | Top pe (push)       | Rear pe (enqueue)      |
| Remove   | Top se (pop)        | Front se (dequeue)     |
| Order    | Last in, first out  | First in, first out    |
| Python   | list (append/pop)   | deque (append/popleft) |
| Use case | Undo, DFS, brackets | BFS, scheduling        |

---

## 5. Time & Space Complexity

| Operation | Array-based    | LL-based |
| --------- | -------------- | -------- |
| push      | O(1) amortized | O(1)     |
| pop       | O(1)           | O(1)     |
| peek      | O(1)           | O(1)     |
| is_empty  | O(1)           | O(1)     |
| Space     | O(n)           | O(n)     |

Array-based preferred in Python (list is dynamic array, cache-friendly).

---

## 6. Real-World Uses

| Use Case            | How Stack is Used                        |
| ------------------- | ---------------------------------------- |
| Browser back button | Pages ko stack mein push, back = pop     |
| Undo operation      | Actions ko push, undo = pop              |
| Function call stack | Each function call push hota hai         |
| Expression parsing  | Operators aur operands stack mein store  |
| DFS traversal       | Next nodes to visit stack mein           |
| Balanced brackets   | Open brackets push, close pe pop & match |
