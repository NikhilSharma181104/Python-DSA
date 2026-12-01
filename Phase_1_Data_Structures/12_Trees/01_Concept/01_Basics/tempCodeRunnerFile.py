def list_to_tree(vals):
    """
    Level-order list se tree banao.
    None = missing node.

    [1, 2, 3, None, None, 4, 5]  →

           1
          / \
         2   3
            / \
           4   5

    Time: O(n), Space: O(n)
    """
    if not vals or vals[0] is None:
        return None

    root = TreeNode(vals[0])
    q = deque([root])
    i = 1

    while q and i < len(vals):
        node = q.popleft()

        # Left child
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            q.append(node.left)
        i += 1

        # Right child
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            q.append(node.right)
        i += 1

    return root

print("--- Build Tree from List ---")
root = list_to_tree([1, 2, 3, 4, 5, None, 6])