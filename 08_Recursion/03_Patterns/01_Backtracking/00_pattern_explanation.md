# Backtracking

## What is Backtracking?

Backtracking = Recursion + **Undo**.

You explore a decision tree: at each step you **choose** a path, **explore** it fully,
then **unchoose** (undo) and try the next path.

```
Decision Tree for subsets of [1, 2]:

                  []
               /      \
           [1]          []
          /    \       /   \
       [1,2]  [1]   [2]    []
```

---

## The Template (Choose → Explore → Unchoose)

```python
def backtrack(state, choices):
    if is_complete(state):        # base case — valid solution found
        result.append(state[:])   # save a COPY (not reference)
        return

    for choice in choices:
        if is_valid(choice, state):
            state.append(choice)           # CHOOSE
            backtrack(state, next_choices) # EXPLORE
            state.pop()                    # UNCHOOSE (undo)
```

The key insight: `state.pop()` restores state so the next branch starts clean.

---

## Files in This Section

| File                           | Sub-Pattern     | Topic                             |
| ------------------------------ | --------------- | --------------------------------- |
| `01_subsets.py`                | Exploration     | Power set — all 2^n subsets       |
| `02_permutations.py`           | Exploration     | All n! permutations               |
| `03_combinations.py`           | Exploration     | nCr combinations                  |
| `04_word_search_grid.py`       | Exploration     | DFS on grid with backtrack        |
| `05_palindrome_partition.py`   | Exploration     | Partition string into palindromes |
| `06_pruning_state_tracking.py` | Pruning / State | N-Queens — prune invalid branches |

---

## Exploration vs Pruning

| Aspect       | Exploration                  | Pruning / State Tracking              |
| ------------ | ---------------------------- | ------------------------------------- |
| What it does | Visits ALL branches          | Cuts branches early if invalid        |
| Example      | Subsets, permutations        | N-Queens, Sudoku solver               |
| Cost         | O(2^n) or O(n!)              | Much less in practice                 |
| How          | Pure choose-explore-unchoose | Add `if is_valid` check before diving |

---

## Time Complexity

| Problem      | Complexity  | Reason                         |
| ------------ | ----------- | ------------------------------ |
| Subsets      | O(2^n)      | Each element included or not   |
| Permutations | O(n!)       | n choices, then n-1, then n-2… |
| Combinations | O(nCr)      | Subset of size r               |
| Word Search  | O(4^(m\*n)) | 4 directions per cell          |
| N-Queens     | O(n!)       | Pruned heavily in practice     |
