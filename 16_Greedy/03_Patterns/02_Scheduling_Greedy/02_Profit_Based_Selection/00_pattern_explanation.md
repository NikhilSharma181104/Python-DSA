# Sub-Pattern: Profit-Based Selection

## Problem

Jobs have **variable durations** (not unit-time). Each job has a start time,
end time, and profit. Jobs cannot overlap. Maximise total profit.

This is **Weighted Interval Scheduling** — a harder variant of Activity
Selection where intervals carry weights (profits).

---

## Why Pure Greedy Fails Here

Sorting by profit desc and greedily picking the highest-profit non-conflicting
job does NOT always give the optimal answer. Counter-example:

```
Jobs: start=[1,1], end=[10,5], profit=[15,8]
Greedy (by profit): pick job1 (profit=15), job2 conflicts → total=15
Optimal: actually same here. But with:
  Jobs: start=[1,2,3], end=[4,5,6], profit=[5,8,5]
  Greedy: pick job2(profit=8), then job1 and job3 conflict → total=8
  Optimal: pick job1(5) + job3(5) = 10  → greedy FAILS
```

We need **DP + Binary Search**.

---

## DP + Binary Search Approach

1. **Sort** jobs by end time.
2. Build `dp[i]` = maximum profit using only the first `i` jobs (sorted by end).
3. For each job `i`:
   - **Skip** job `i`: `dp[i] = dp[i-1]`
   - **Take** job `i`: `dp[i] = profit[i] + dp[last_compatible]`
     where `last_compatible` = index of latest job ending ≤ start[i]
     → found with **binary search** on the sorted end-time array.
4. Answer = `dp[n]`.

```
jobs = [(1,2,50),(3,5,20),(6,19,100),(2,100,200)]
Sort by end: (1,2,50),(3,5,20),(6,19,100),(2,100,200)
ends (sentinel 0): [0, 2, 5, 19, 100]

dp[0] = 0  (no jobs)
(1,2,50):    bisect_right([0], 1)    = 1 → dp[0]=0  → dp[1]=max(dp[0], 0+50)  = 50
(3,5,20):    bisect_right([0,2], 3)  = 2 → dp[1]=50 → dp[2]=max(50, 50+20)    = 70
(6,19,100):  bisect_right([0,2,5],6) = 3 → dp[2]=70 → dp[3]=max(70, 70+100)   = 170
(2,100,200): bisect_right([0,2,5,19],2)=2 → dp[1]=50 → dp[4]=max(170,50+200)  = 250

Answer: 250
```

---

## Greedy Variant: Most Profit Assigning Work (LC 826)

Workers have abilities; jobs have difficulty and profit. Each worker takes
the **best (highest-profit) job they can do** (difficulty ≤ ability).

Greedy (sorting + two-pointer):

1. Sort jobs by difficulty; sort workers by ability.
2. Maintain `best` = highest profit seen so far in jobs.
3. For each worker (in ability order), unlock jobs they can do, update `best`.
4. Add `best` to total (every worker earns the best available profit for them).

```python
jobs.sort(key=lambda x: x[0])   # by difficulty
workers.sort()
best = 0; j = 0
for ability in workers:
    while j < len(jobs) and jobs[j][0] <= ability:
        best = max(best, jobs[j][1]); j += 1
    total += best
```

---

## Time & Space

| Problem                           | Approach           | Time       | Space |
| --------------------------------- | ------------------ | ---------- | ----- |
| LC 1235 Weighted Job Scheduling   | DP + bisect        | O(n log n) | O(n)  |
| LC 826 Most Profit Assigning Work | Sort + two-pointer | O(n log n) | O(n)  |

---

## Files in This Sub-folder

| File                     | Content                                     |
| ------------------------ | ------------------------------------------- |
| `01_profit_selection.py` | LC 1235, LC 826, job reconstruction variant |
