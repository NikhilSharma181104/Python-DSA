# Trees — Algorithms

## Files in This Section

| File                     | Algorithm                                      | Time | Space | Key Problem           |
| ------------------------ | ---------------------------------------------- | ---- | ----- | --------------------- |
| `01_morris_traversal.py` | Morris Traversal — O(1) space inorder/preorder | O(n) | O(1)  | Inorder without stack |
| `02_lca_algorithm.py`    | Lowest Common Ancestor                         | O(n) | O(n)  | LC 236, LC 235        |

---

## Why These?

**Morris Traversal:**
Tree traversal normally O(h) space (recursion/stack).
Morris uses tree's NULL pointers temporarily as "threads" → O(1) space.
Interview mein O(1) space traversal pucha jaye to Morris.

**LCA (Lowest Common Ancestor):**
Do nodes p aur q ka woh common ancestor dhundo jo sabse neeche ho.
Almost every tree problem mein LCA ka concept kaam aata hai.
BST mein O(log n) possible, general tree mein O(n).
