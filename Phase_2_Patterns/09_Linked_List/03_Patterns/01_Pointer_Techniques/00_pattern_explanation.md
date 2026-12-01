# Pattern 1: Pointer Techniques (Fast-Slow)

## What is it?

Do pointers use karo — ek slow (1 step) aur ek fast (2 steps).
Unka relative speed difference kaam aata hai.

```
slow: head → 1 step per iteration
fast: head → 2 steps per iteration

[1] → [2] → [3] → [4] → [5] → None
 s
 f

After 1 step:
[1] → [2] → [3] → [4] → [5] → None
       s
             f

After 2 steps:
[1] → [2] → [3] → [4] → [5] → None
             s
                         f
→ slow is at middle!
```

## When to Use?

- "Middle of linked list dhundo"
- "Cycle detect karo"
- "Cycle ka starting point dhundo"
- "Nth node from end dhundo"
- "Palindrome check karo"

## Template

```python
slow, fast = head, head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
# slow is at middle
```

## Time & Space

- Time: O(n)
- Space: O(1) — no extra data structure

## Problems in This Folder

| File                     | Problem                        | Difficulty |
| ------------------------ | ------------------------------ | ---------- |
| `01_find_middle.py`      | Middle of Linked List (LC 876) | Easy       |
| `02_detect_cycle.py`     | Linked List Cycle (LC 141)     | Easy       |
| `03_find_cycle_start.py` | Linked List Cycle II (LC 142)  | Medium     |
