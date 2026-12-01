# Pattern 2: Scheduling Greedy

## What is it?

Problems where tasks/jobs must be **scheduled** subject to constraints
(deadlines, overlaps, worker abilities) to maximise profit or the number
of completed jobs.

Two distinct sub-patterns depending on whether jobs have unit or variable time.

---

## Sub-Pattern 2a: Deadline-Based Scheduling (Unit Time Jobs)

Each job takes exactly 1 time unit. Maximise profit by scheduling
jobs before their deadlines.

```
Jobs: [(profit=100, d=2), (profit=27, d=2), (profit=25, d=1),
       (profit=19, d=1), (profit=15, d=3)]

Sort by profit desc: 100, 27, 25, 19, 15
Slots: [_, _, _]  (1..3)

  100 (d=2): latest free ≤ 2 → slot 2  [_, 100, _]
   27 (d=2): latest free ≤ 2 → slot 1  [27, 100, _]
   25 (d=1): slot 1 taken → skip
   19 (d=1): slot 1 taken → skip
   15 (d=3): slot 3 free    [27, 100, 15]
Total profit = 142
```

**Greedy rule:** Sort by profit descending. Fill **latest** free slot ≤ deadline.
Optimisation: Union-Find reduces from O(n²) to O(n log n).

---

## Sub-Pattern 2b: Profit-Based / Weighted Job Scheduling (Variable Time Jobs)

Jobs have arbitrary start/end times and profits. Pure greedy fails.
Use **DP + binary search**:

```
Sort by end time.
dp[i] = max profit from first i jobs.
For each job i:
  dp[i] = max(dp[i-1],              ← skip
              profit[i] + dp[k])    ← take; k = last job ending ≤ start[i]
Answer = dp[n]
```

---

## Comparison: Unit-Time vs Variable-Time

| Aspect          | Unit-Time (Deadline)         | Variable-Time (Weighted) |
| --------------- | ---------------------------- | ------------------------ |
| Job duration    | 1 unit each                  | Arbitrary [start, end]   |
| Approach        | Greedy (sort by profit)      | DP + binary search       |
| Overlap check   | Slot already filled?         | end[j] <= start[i]       |
| Time complexity | O(n²) naive / O(n log n) DSU | O(n log n)               |
| Classic problem | Job Sequencing               | LC 1235                  |

---

## Templates

### 2a — Deadline Scheduling (naive)

```python
jobs.sort(key=lambda x: -x[1])          # sort by profit desc
slots = [False] * (max_deadline + 1)
for job_id, profit, deadline in jobs:
    for slot in range(deadline, 0, -1):  # latest slot first
        if not slots[slot]:
            slots[slot] = True
            total += profit
            break
```

### 2b — Weighted Job Scheduling (DP)

```python
from bisect import bisect_right
jobs.sort(key=lambda x: x[1])           # sort by end time
dp = [0] * (n + 1); ends = [0]
for i, (s, e, p) in enumerate(jobs):
    k = bisect_right(ends, s) - 1
    dp[i+1] = max(dp[i], dp[k] + p)
    ends.append(e)
return dp[n]
```

---

## Time & Space

| Problem                             | Time       | Space |
| ----------------------------------- | ---------- | ----- |
| Deadline scheduling (naive O(n²))   | O(n²)      | O(n)  |
| Deadline scheduling (DSU)           | O(n log n) | O(n)  |
| Weighted job scheduling (LC 1235)   | O(n log n) | O(n)  |
| Most profit assigning work (LC 826) | O(n log n) | O(n)  |

---

## Files in This Section

| File / Folder                   | Content                                  |
| ------------------------------- | ---------------------------------------- |
| `01_deadline_scheduling.py`     | Job sequencing: naive + Union-Find (DSU) |
| `02_profit_selection.py`        | Weighted job scheduling, LC 1235, LC 826 |
| `01_Deadline_Based_Scheduling/` | Sub-folder: deep dive, LC 1235 link      |
| `02_Profit_Based_Selection/`    | Sub-folder: DP+bisect approach, LC 826   |
