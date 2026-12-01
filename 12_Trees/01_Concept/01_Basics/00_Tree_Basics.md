# Tree Basics

## Files in This Section

| File                   | Topic                                          |
| ---------------------- | ---------------------------------------------- |
| `01_what_is_tree.py`   | TreeNode class, helpers, basic properties      |
| `02_binary_tree.py`    | Full BinaryTree class with all operations      |
| `03_types_of_trees.py` | Full, Complete, Perfect, Balanced, BST, Skewed |

---

## 1. Tree Terminology

```
        1          ← Root (depth 0, level 1)
       / \
      2   3        ← Internal Nodes (depth 1, level 2)
     / \   \
    4   5   6      ← Leaves (depth 2, level 3)
```

| Term          | Definition                        | Example (tree above)   |
| ------------- | --------------------------------- | ---------------------- |
| Root          | Top node - no parent              | 1                      |
| Leaf          | Node with no children             | 4, 5, 6                |
| Internal Node | Node with at least one child      | 1, 2, 3                |
| Parent        | Node directly above               | 2 is parent of 4, 5    |
| Child         | Node directly below               | 4, 5 are children of 2 |
| Sibling       | Nodes with same parent            | 4 and 5                |
| Height        | Longest root-to-leaf path (edges) | 2                      |
| Depth         | Root-to-node edges                | depth(4) = 2           |
| Level         | Depth + 1 (root = level 1)        | 4 is at level 3        |
| Degree        | Number of children                | degree(2) = 2          |
| Subtree       | A node + all its descendants      | Subtree rooted at 2    |

---

## 2. Binary Tree vs N-ary Tree

```
Binary Tree:         N-ary Tree (3-ary):
   1                      1
  / \                   / | \
 2   3                 2  3  4
```

- **Binary Tree**: Har node mein at most 2 children (left aur right)
- **N-ary Tree**: Har node mein N children ho sakte hain

---

## 3. TreeNode Class

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

---

## 4. Time Complexity

### What do these trees look like?

**General Tree** — no ordering rule, any number of children, no structure to exploit:

```
        A
      / | \
     B  C  D
    /      |
   E        F
```

To find F, you must visit every node one by one → O(n)

---

**BST (Balanced)** — left < root < right, AND height is kept minimal (≈ log n levels):

```
         4
        / \
       2   6
      / \ / \
     1  3 5  7
```

n = 7 nodes, height = 2 (log₂7 ≈ 3)
To search 5: 4 → 6 → 5 (only 3 steps, not 7) → O(log n)

---

**BST (Skewed / Worst Case)** — still a valid BST but inserted in sorted order, degenerates into a linked list:

```
1
 \
  2
   \
    3
     \
      4
       \
        5
```

n = 5 nodes, height = 4 (same as n)
To search 5: 1 → 2 → 3 → 4 → 5 (all nodes visited) → O(n)

---

**Key Insight:**

- Balanced BST: height = O(log n) → each operation cuts search space in half
- Skewed BST: height = O(n) → no benefit over a plain array scan
- General Tree: no ordering at all → always O(n) for search

---

| Operation | General Tree | BST (balanced) | BST (worst/skewed) |
| --------- | ------------ | -------------- | ------------------ |
| Search    | O(n)         | O(log n)       | O(n)               |
| Insert    | O(n)         | O(log n)       | O(n)               |
| Delete    | O(n)         | O(log n)       | O(n)               |
| Traversal | O(n)         | O(n)           | O(n)               |
| Height    | O(n)         | O(log n)       | O(n)               |

---

## 5. Why Trees?

- **Hierarchical data**: File system, HTML DOM, org charts
- **Fast search**: BST gives O(log n) vs O(n) for arrays
- **Expression parsing**: Expression trees
- **Priority queues**: Heaps (special trees)
- **Routing**: Tries for string lookup
