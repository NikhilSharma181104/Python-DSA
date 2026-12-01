# Pattern 2: Reversal

## What is it?

Linked list ke nodes ke pointers ko ulta karo — in-place, O(1) space.

```
Before: [1] → [2] → [3] → [4] → [5] → None
After:  None ← [1] ← [2] ← [3] ← [4] ← [5]
        (new head = 5)
```

## Core Technique: prev / curr / next

```python
prev, curr = None, head
while curr:
    nxt = curr.next    # 1. save next
    curr.next = prev   # 2. reverse pointer
    prev = curr        # 3. move prev forward
    curr = nxt         # 4. move curr forward
# prev = new head
```

## When to Use?

- "Reverse entire linked list"
- "Reverse in groups of k"
- "Palindrome check (reverse second half)"
- "Reorder list (reverse second half)"

## Template

```python
def reverse(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev   # new head
```

## Time & Space

- Time: O(n)
- Space: O(1) iterative, O(n) recursive

## Problems in This Folder

| File                    | Problem                          | Difficulty |
| ----------------------- | -------------------------------- | ---------- |
| `01_reverse_list.py`    | Reverse Linked List (LC 206)     | Easy       |
| `02_reverse_k_group.py` | Reverse Nodes in k-Group (LC 25) | Hard       |
