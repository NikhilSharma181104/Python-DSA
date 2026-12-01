# Introduction to Greedy Algorithms

## What is a Greedy Algorithm?

A greedy algorithm builds a solution piece by piece. At each step it makes
the **locally optimal choice** — the one that looks best right now — hoping
that a sequence of local optima leads to a globally optimal solution.

---

## Key Properties

For a greedy algorithm to guarantee an optimal solution the problem must have:

1. **Greedy Choice Property** — A global optimum can be reached by making
   locally optimal (greedy) choices. Past choices never need to be revisited.

2. **Optimal Substructure** — An optimal solution to the problem contains
   optimal solutions to its subproblems.

---

## Greedy vs Dynamic Programming

| Aspect        | Greedy                                | DP                               |
| ------------- | ------------------------------------- | -------------------------------- |
| Choices       | One greedy choice per step            | Explores all choices per step    |
| Revisit past? | No                                    | No (memoised), but considers all |
| Correctness   | Only when greedy choice is provable   | Always optimal                   |
| Speed         | Usually O(n log n)                    | Usually O(n²) or O(n·W)          |
| Examples      | Activity selection, Huffman, Dijkstra | 0/1 Knapsack, LCS, Edit distance |

---

## When to Use Greedy?

Usually applied to **optimisation problems** (minimum cost, maximum profit,
shortest path) where local choices reliably yield global optimality.

Red flags that mean DP is needed instead:

- Counter-example breaks the greedy: e.g. coins [1,3,4] for amount 6
  (greedy gives 4+1+1=3 coins; DP gives 3+3=2 coins).
- Items cannot be fractioned (0/1 knapsack).
- Future choices depend on several past choices.

---

## How to Verify a Greedy is Correct

**Exchange Argument:** Assume an optimal solution O differs from the greedy
solution G. Show that swapping any element of O with the corresponding greedy
choice produces a solution at least as good. If the exchange never hurts,
the greedy is optimal.

---

## Classic Problems That Use Greedy

| Problem                  | Greedy Strategy                             |
| ------------------------ | ------------------------------------------- |
| Coin change (standard)   | Always pick the largest coin that fits      |
| Activity selection       | Always pick the activity that ends earliest |
| Fractional Knapsack      | Highest value-to-weight ratio first         |
| Huffman coding           | Merge two smallest frequencies first        |
| Job scheduling           | Sort by deadline; fill latest free slot     |
| Minimum platforms        | Sort arrivals and departures, two-pointer   |
| Jump Game                | Track furthest reachable index              |
| Kruskal's MST            | Sort edges by weight, add if no cycle       |
| Dijkstra's shortest path | Always relax the closest unvisited node     |

---

## Files in This Section

| File                   | Content                                                 |
| ---------------------- | ------------------------------------------------------- |
| `01_what_is_greedy.py` | Coin change — classic greedy introduction               |
| `02_greedy_vs_dp.py`   | Activity selection & 0/1 knapsack compared side-by-side |
