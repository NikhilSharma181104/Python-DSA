# Pattern 3: Merge Lists

## What is it?

Do linked lists ko merge karo ya ek list ko do mein split karo.
Dummy node use karna edge cases simplify karta hai.

```
Merge Two Sorted:
List 1: [1] → [3] → [5]
List 2: [2] → [4] → [6]
Result: [1] → [2] → [3] → [4] → [5] → [6]

Split at Middle:
[1] → [2] → [3] → [4] → [5]
First half:  [1] → [2] → [3]
Second half: [4] → [5]
```

## When to Use?

- "Merge two sorted linked lists"
- "Sort a linked list (merge sort)"
- "Merge k sorted lists"
- "Split list into two halves"
- "Reorder list (split + reverse + merge)"

## Dummy Node Trick

```python
dummy = ListNode(0)
curr = dummy

# ... build result list by attaching nodes to curr ...

return dummy.next   # actual head
```

Dummy node se head change hone ki tension nahi — always `dummy.next` return karo.

## Template: Merge Two Sorted

```python
def merge(l1, l2):
    dummy = ListNode(0)
    curr = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            curr.next = l1
            l1 = l1.next
        else:
            curr.next = l2
            l2 = l2.next
        curr = curr.next
    curr.next = l1 or l2   # attach remaining
    return dummy.next
```

## Template: Merge k Sorted (Min-Heap)

```python
import heapq

heap = []
for node in lists:
    if node:
        heapq.heappush(heap, node)   # requires __lt__ on ListNode

dummy = ListNode(0)
curr = dummy
while heap:
    node = heapq.heappop(heap)
    curr.next = node
    curr = curr.next
    if node.next:
        heapq.heappush(heap, node.next)
return dummy.next
```

## Time & Space

| Operation      | Time       | Space    |
| -------------- | ---------- | -------- |
| Merge two      | O(n + m)   | O(1)     |
| Split          | O(n)       | O(1)     |
| Merge k (heap) | O(n log k) | O(k)     |
| Merge k (D&C)  | O(n log k) | O(log k) |

## Problems in This Folder

| File                     | Problem                             | Difficulty |
| ------------------------ | ----------------------------------- | ---------- |
| `01_merge_two_sorted.py` | Merge Two Sorted Lists (LC 21)      | Easy       |
| `02_split_list.py`       | Split Linked List in Parts (LC 725) | Medium     |
| `03_merge_k_sorted.py`   | Merge k Sorted Lists (LC 23)        | Hard       |
