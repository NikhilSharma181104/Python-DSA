# Stack — Operations

## Why is this section different from Arrays/Strings?

Arrays mein traversal aur sorting straightforward hain — direct index access.
Stack mein LIFO constraint hai:

- **Traversal** = stack ko empty karo ya temp stack use karo
- **Sorting** = ek extra stack use karke sort karo
- **Reversing** = stack ki natural property — reverse free hai!

---

## Files in This Section

| File                    | Topic                                               |
| ----------------------- | --------------------------------------------------- |
| `01_stack_traversal.py` | Print/visit all elements (destructive + temp stack) |
| `02_stack_sorting.py`   | Sort a stack using one extra stack                  |
| `03_stack_reversal.py`  | Reverse a stack using recursion / another stack     |

---

## 1. Stack Traversal

Stack directly "traverse" nahi ki ja sakti bina pop kiye.

```
Stack: [1, 2, 3, 4, 5]  ← top

Option A: Destructive (pop karte jao)
  pop → 5, 4, 3, 2, 1

Option B: Temp stack (order preserve karo)
  Move to temp: temp=[5,4,3,2,1]
  Print from temp: print 5,4,3,2,1
  Move back: original restored

Option C: Convert to list (safest)
  list(stack)[-1::-1]  → view without destroying
```

---

## 2. Stack Sorting

Ek extra stack use karke sort karo — O(n²) time, O(n) space.

```
Input:  stack = [3, 1, 4, 2]  (top = 2)
Output: stack = [4, 3, 2, 1]  (top = 1, ascending bottom to top)

Algorithm:
  temp = []
  while input not empty:
    x = input.pop()
    while temp and temp[-1] > x:
        input.push(temp.pop())   ← move back elements bigger than x
    temp.push(x)
  input = temp (reversed to get correct order)
```

---

## 3. Stack Reversal

Stack ko reverse karo — recursion se O(n) time, O(n) space.

```
Original: [1, 2, 3]  ← top = 3
Reversed: [3, 2, 1]  ← top = 1
```

Recursion approach:

1. Poora stack empty hone tak pop karte jao (call stack pe store)
2. Wapas aate waqt bottom mein insert karo

---

## Time & Space

| Operation | Time  | Space (extra)        |
| --------- | ----- | -------------------- |
| Traversal | O(n)  | O(n) temp stack      |
| Sorting   | O(n²) | O(n) extra stack     |
| Reversal  | O(n)  | O(n) recursion/stack |
