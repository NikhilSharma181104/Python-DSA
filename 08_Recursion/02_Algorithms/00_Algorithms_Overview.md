# Recursion Algorithms Overview

Key algorithms that are fundamentally recursive in nature — not patterns,
but standalone techniques worth knowing by name.

---

## Files in This Section

| File                         | Algorithm       | Key Idea                                    |
| ---------------------------- | --------------- | ------------------------------------------- |
| `01_tower_of_hanoi.py`       | Tower of Hanoi  | Move n disks via 3 pegs using recursion     |
| `02_flood_fill.py`           | Flood Fill      | DFS/recursion on 2D grid (paint bucket)     |
| `03_generate_parentheses.py` | Generate Parens | Build all valid bracket strings recursively |

---

## Summary

| Algorithm       | Recurrence            | Time      | Space   |
| --------------- | --------------------- | --------- | ------- |
| Tower of Hanoi  | T(n) = 2T(n-1) + O(1) | O(2^n)    | O(n)    |
| Flood Fill      | T = O(m\*n)           | O(m\*n)   | O(m\*n) |
| Generate Parens | —                     | O(4^n/√n) | O(n)    |

---

## Why These Are "Algorithms" (not patterns)

- **Tower of Hanoi** — classic recursion teaching example, pure mathematical structure
- **Flood Fill** — used in image editors, game engines; recursion on grids
- **Generate Parentheses** — constraint-based generation, bridges into backtracking
