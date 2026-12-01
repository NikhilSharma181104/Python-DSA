# Linked List Basics

## Files in This Section

| File                         | Topic                                        |
| ---------------------------- | -------------------------------------------- |
| `01_what_is_linked_list.py`  | Node class, SLL structure, basic concepts    |
| `02_singly_linked_list.py`   | Full SLL — insert, delete, search, display   |
| `03_doubly_linked_list.py`   | DLL — prev + next pointers, all operations   |
| `04_circular_linked_list.py` | Circular SLL — last node points back to head |

---

## 1. What is a Linked List?

Linked List ek linear data structure hai jisme elements (nodes) memory mein scattered hote hain aur pointers se connected hote hain.

```
Node:
┌──────┬──────┐
│ data │ next │──→ next node
└──────┴──────┘

Singly Linked List:
┌──────┬──────┐   ┌──────┬──────┐   ┌──────┬──────┐
│  10  │  ●───┼──→│  20  │  ●───┼──→│  30  │ None │
└──────┴──────┘   └──────┴──────┘   └──────┴──────┘
  head
```

---

## 2. Types of Linked Lists

### Singly Linked List (SLL)

```
[10] → [20] → [30] → None
```

- Har node mein: `data` + `next`
- Sirf forward traverse possible

### Doubly Linked List (DLL)

```
None ← [10] ⇄ [20] ⇄ [30] → None
```

- Har node mein: `prev` + `data` + `next`
- Forward aur backward dono traverse possible

### Circular Linked List

```
[10] → [20] → [30] → (back to [10])
```

- Last node ka `next` → head
- Infinite loop possible — careful traversal needed

---

## 3. Node Class (Python)

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

---

## 4. Array vs Linked List

| Feature         | Array            | Linked List       |
| --------------- | ---------------- | ----------------- |
| Memory          | Contiguous       | Scattered         |
| Access          | O(1) by index    | O(n) — traverse   |
| Insert at front | O(n) — shift     | O(1)              |
| Insert at end   | O(1) amortized   | O(n) without tail |
| Delete at front | O(n) — shift     | O(1)              |
| Cache friendly  | ✅ Yes           | ❌ No             |
| Dynamic size    | ✅ (Python list) | ✅                |

---

## 5. Time Complexity

| Operation      | Singly LL | Doubly LL |
| -------------- | --------- | --------- |
| Access (index) | O(n)      | O(n)      |
| Search         | O(n)      | O(n)      |
| Insert at head | O(1)      | O(1)      |
| Insert at tail | O(n)\*    | O(1)\*\*  |
| Insert at mid  | O(n)      | O(n)      |
| Delete at head | O(1)      | O(1)      |
| Delete at tail | O(n)      | O(1)\*\*  |
| Delete at mid  | O(n)      | O(n)      |

\*O(1) if tail pointer maintained  
\*\*O(1) if tail pointer maintained

---

## 6. Space Complexity

O(n) — n nodes store karne ke liye

Extra pointer overhead:

- SLL: 1 pointer per node
- DLL: 2 pointers per node
