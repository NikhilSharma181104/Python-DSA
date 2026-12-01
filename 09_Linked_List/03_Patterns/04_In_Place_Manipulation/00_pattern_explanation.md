# Pattern 4: In-Place Manipulation

## What is it?

Extra space use kiye bina pointers ko rewire karo.
Nodes ko move nahi karte — sirf `next` pointers change karte hain.

```
Delete Nth from End:
[1] → [2] → [3] → [4] → [5]   n=2
                  ↑ delete this
Result: [1] → [2] → [3] → [5]

Reorder List:
[1] → [2] → [3] → [4] → [5]
→ [1] → [5] → [2] → [4] → [3]
```

## When to Use?

- "Delete nth node from end"
- "Reorder list (L0→Ln→L1→Ln-1)"
- "Remove duplicates from sorted list"
- "Swap pairs"

## Key Techniques

### Two-pointer gap (nth from end)

```python
fast = head
for _ in range(n):
    fast = fast.next
# Now fast is n steps ahead of slow
while fast.next:
    slow = slow.next
    fast = fast.next
# slow.next is the node to delete
slow.next = slow.next.next
```

### Dummy node (handles head deletion)

```python
dummy = ListNode(0)
dummy.next = head
slow = dummy   # start slow at dummy, not head
```

## Time & Space

- Time: O(n)
- Space: O(1)

## Problems in This Folder

| File                        | Problem                          | Difficulty |
| --------------------------- | -------------------------------- | ---------- |
| `01_delete_nth_from_end.py` | Remove Nth Node From End (LC 19) | Medium     |
| `02_reorder_list.py`        | Reorder List (LC 143)            | Medium     |
