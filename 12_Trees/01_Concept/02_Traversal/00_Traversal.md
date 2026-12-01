# Tree Traversal

## Files in This Section

| File                          | Topic                                |
| ----------------------------- | ------------------------------------ |
| `01_inorder_traversal.py`     | L → Root → R (sorted for BST)        |
| `02_preorder_traversal.py`    | Root → L → R (copy tree, serialize)  |
| `03_postorder_traversal.py`   | L → R → Root (delete tree, evaluate) |
| `04_level_order_traversal.py` | BFS level-by-level                   |

---

## DFS vs BFS

| Type      | Order          | Uses Stack/Recursion | Use Case                        |
| --------- | -------------- | -------------------- | ------------------------------- |
| Inorder   | L → Root → R   | Stack / Recursion    | BST sorted output, kth smallest |
| Preorder  | Root → L → R   | Stack / Recursion    | Copy tree, path problems        |
| Postorder | L → R → Root   | Stack / Recursion    | Delete tree, evaluate expr tree |
| BFS       | Level by Level | Queue (deque)        | Shortest path, level problems   |

---

## Example Tree

```
         1
        / \
       2   3
      / \
     4   5
```

| Traversal   | Output        |
| ----------- | ------------- |
| Inorder     | 4 2 5 1 3     |
| Preorder    | 1 2 4 5 3     |
| Postorder   | 4 5 2 3 1     |
| Level Order | 1 / 2 3 / 4 5 |

---

## When to Use What?

- **Inorder** → BST problems (gives sorted order)
- **Preorder** → Serialize tree, path from root problems
- **Postorder** → Delete/free tree, bottom-up computation (height, diameter)
- **Level Order** → Minimum depth, level-based problems, shortest path

---

## Time & Space

| Traversal   | Time | Space (stack/queue)  |
| ----------- | ---- | -------------------- |
| Inorder     | O(n) | O(h) — h = height    |
| Preorder    | O(n) | O(h)                 |
| Postorder   | O(n) | O(h)                 |
| Level Order | O(n) | O(w) — w = max width |
