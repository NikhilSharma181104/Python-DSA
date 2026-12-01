# Linked List Traversal

## Files in This Section

| File                       | Topic                                                     |
| -------------------------- | --------------------------------------------------------- |
| `01_forward_traversal.py`  | SLL, DLL, Circular LL — forward traversal                 |
| `02_reverse_traversal.py`  | SLL, DLL, Circular, Doubly Circular — reverse traversal   |
| `03_traversal_examples.py` | Print, search, count, sum, min/max for SLL, DLL, Circular |

---

## 1. Forward Traversal

### SLL / DLL (same pattern)

```
head → [10] → [20] → [30] → None
         ↑
       curr starts here, moves right via curr.next
```

```python
curr = head
while curr:
    print(curr.val)
    curr = curr.next
```

- Termination: `curr == None`
- Time: O(n), Space: O(1)

---

### Circular LL

```
head
  ↓
[10] → [20] → [30] → [40] → [50]
  ↑                            │
  └────────────────────────────┘
```

```python
if not head:
    return
curr = head
while True:
    print(curr.val)
    curr = curr.next
    if curr == head:   # ← full round complete, stop
        break
```

⚠️ `while curr` mat use karo — None kabhi nahi aayega, infinite loop hoga!

- Termination: `curr == head`
- Time: O(n), Space: O(1)

---

## 2. Reverse Traversal

### Option A: DLL — prev pointer (O(1) space)

```python
curr = tail
while curr:
    print(curr.val)
    curr = curr.prev
```

### Option B: Recursive SLL (O(n) space)

```python
def reverse_print(node):
    if not node:
        return
    reverse_print(node.next)   # pehle aage jao
    print(node.val)            # wapas aate waqt print karo
```

### Option C: Collect then reverse (O(n) space)

```python
vals = []
curr = head
while curr:
    vals.append(curr.val)
    curr = curr.next
print(vals[::-1])
```

### Option D: Doubly Circular LL — prev pointer (O(1) space)

```python
curr = tail
while True:
    print(curr.val)
    curr = curr.prev
    if curr == tail:   # full round complete
        break
```

### Option E: Circular SLL — collect + reverse (O(n) space)

```python
vals = []
curr = head
while True:
    vals.append(curr.val)
    curr = curr.next
    if curr == head:
        break
for val in reversed(vals):
    print(val)
```

---

## 3. Termination Conditions (Summary)

| List Type       | Forward terminates on | Reverse terminates on           |
| --------------- | --------------------- | ------------------------------- |
| SLL             | `curr == None`        | N/A (no prev)                   |
| DLL             | `curr == None`        | `curr == None`                  |
| Circular SLL    | `curr == head`        | `curr == tail` (collect needed) |
| Doubly Circular | `curr == head`        | `curr == tail`                  |

---

## 4. Time & Space

| Traversal Type        | Time | Space (extra)   |
| --------------------- | ---- | --------------- |
| Forward SLL/DLL/Circ  | O(n) | O(1)            |
| Reverse — DLL/DCirc   | O(n) | O(1)            |
| Reverse — Recursive   | O(n) | O(n) call stack |
| Reverse — Collect+Rev | O(n) | O(n)            |
