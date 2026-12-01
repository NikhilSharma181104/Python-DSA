# Dynamic Programming Basics

## Files in This Section

| File                              | Topic                                         |
| --------------------------------- | --------------------------------------------- |
| `01_what_is_dp.py`                | Overlapping subproblems, optimal substructure |
| `02_memoization_vs_tabulation.py` | Top-down vs bottom-up, when to use which      |
| `03_dp_problem_identification.py` | How to recognise a DP problem, state design   |

---

## 1. What is Dynamic Programming?

An optimisation technique for problems with:

1. **Overlapping subproblems** — same sub-problem is solved multiple times
2. **Optimal substructure** — optimal solution built from optimal sub-solutions

```
Fibonacci naive (NO memoisation):
  fib(5)
  ├── fib(4)
  │   ├── fib(3)          ← computed AGAIN below
  │   │   ├── fib(2)
  │   │   └── fib(1)
  │   └── fib(2)
  └── fib(3)              ← duplicate work
      ├── fib(2)
      └── fib(1)

Time: O(2^n)  → with DP: O(n)
```

---

## 2. Two Approaches

### Top-Down (Memoisation)

- Start from the original problem
- Recurse into subproblems
- Cache results to avoid recomputation
- Natural — follows the recurrence directly

```python
memo = {}
def fib(n):
    if n <= 1: return n
    if n in memo: return memo[n]
    memo[n] = fib(n-1) + fib(n-2)
    return memo[n]
```

### Bottom-Up (Tabulation)

- Start from the smallest subproblems
- Fill a table iteratively
- No recursion overhead
- Often more space-efficient

```python
def fib(n):
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]
```

---

## 3. How to Identify a DP Problem

Ask these questions:

| Question                                       | If YES → likely DP |
| ---------------------------------------------- | ------------------ |
| Can the problem be broken into subproblems?    | ✓                  |
| Do subproblems overlap?                        | ✓                  |
| Are you asked for count / min / max / boolean? | ✓                  |
| Does "choose or not choose" appear?            | ✓ (Knapsack)       |
| Does it involve a sequence or string?          | ✓ (LIS, LCS)       |
| Is there a grid with movement rules?           | ✓ (Grid DP)        |

---

## 4. State Design — The Key Skill

DP state = the minimum information needed to describe a subproblem uniquely.

| Problem         | State    | Meaning                                   |
| --------------- | -------- | ----------------------------------------- |
| Fibonacci       | dp[i]    | fib(i)                                    |
| Climbing stairs | dp[i]    | ways to reach step i                      |
| 0/1 Knapsack    | dp[i][w] | max value using first i items, capacity w |
| LCS             | dp[i][j] | LCS of s1[:i] and s2[:j]                  |
| Grid paths      | dp[r][c] | paths to reach cell (r,c)                 |

---

## 5. Time & Space

| Approach    | Time        | Space        |
| ----------- | ----------- | ------------ |
| Brute force | Exponential | O(n)         |
| Memoisation | O(states)   | O(states)    |
| Tabulation  | O(states)   | O(states)    |
| Optimised   | O(states)   | O(1) or O(n) |

Space optimisation: if dp[i] only depends on dp[i-1], use two variables instead of full array.
