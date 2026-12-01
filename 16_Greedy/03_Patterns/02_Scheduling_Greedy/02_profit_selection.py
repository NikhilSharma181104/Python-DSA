# ============================================================
# Profit-Based Selection — Weighted Job Scheduling
# ============================================================
# Unlike unit-time scheduling, jobs here have arbitrary durations.
# Jobs are defined by (start, end, profit). Non-overlapping subset.
# Goal: maximise total profit.
#
# Pure greedy (sort by profit, greedily pick highest) FAILS:
#   jobs = [(1,3,5),(2,4,8),(3,5,5)]
#   Greedy picks (2,4,8), then both others conflict → total=8
#   Optimal: (1,3,5)+(3,5,5)=10  → greedy WRONG
#
# Correct approach: DP + Binary Search (Weighted Interval Scheduling)
#   Sort by end time.
#   dp[i] = max profit considering first i sorted jobs.
#   For each job i: either skip (dp[i-1]) or take (profit[i]+dp[k])
#   where k = latest job whose end <= start[i]  (binary search).
#
# Time: O(n log n)  |  Space: O(n)
# ============================================================

from typing import List, Tuple
from bisect import bisect_right


# ----------------------------------------------------------
# LeetCode 1235: Maximum Profit in Job Scheduling  (Hard)
# ----------------------------------------------------------
def job_scheduling(startTime: List[int],
                   endTime:   List[int],
                   profit:    List[int]) -> int:
    """
    Return maximum profit from a non-overlapping subset of jobs.

    Trace — starts=[1,2,3,3], ends=[3,4,5,6], profits=[50,10,40,70]:
      Sort by end: (1,3,50),(2,4,10),(3,5,40),(3,6,70)
      ends=[0,3,4,5,6]
      dp[1]=max(0, 0+50)=50
      dp[2]=max(50, 0+10)=50  (bisect_right([0,3],2)=1 → dp[0]=0)
      dp[3]=max(50, 50+40)=90 (bisect_right([0,3,4],3)=2 → dp[1]=50)
      dp[4]=max(90, 50+70)=120(bisect_right([0,3,4,5],3)=2 → dp[1]=50)
      Answer: 120

    >>> job_scheduling([1,2,3,3],[3,4,5,6],[50,10,40,70])
    120
    >>> job_scheduling([1,2,3,4,6],[3,5,10,6,9],[20,20,100,70,60])
    150
    >>> job_scheduling([1,3,6,2],[2,5,19,100],[50,20,100,200])
    250
    """
    jobs = sorted(zip(startTime, endTime, profit), key=lambda x: x[1])
    n    = len(jobs)
    dp   = [0] * (n + 1)
    ends = [0]                          # sentinel; ends[i] = end of jobs[i-1]

    for i, (s, e, p) in enumerate(jobs):
        k        = bisect_right(ends, s) - 1    # latest compatible job index
        dp[i+1]  = max(dp[i], dp[k] + p)
        ends.append(e)

    return dp[n]


# ----------------------------------------------------------
# LeetCode 826: Most Profit Assigning Work  (Medium)
# ----------------------------------------------------------
# Workers have abilities. Jobs have (difficulty, profit).
# Each worker earns the profit of the BEST job they can do.
# Maximise TOTAL profit across all workers.
#
# Key insight: sort both jobs (by difficulty) and workers (by ability).
# Sweep through workers; maintain running maximum profit achievable.
#
# Trace — difficulty=[2,4,6,8,10], profit=[10,20,30,40,50], worker=[4,5,6,7]:
#   Jobs sorted by difficulty: (2,10),(4,20),(6,30),(8,40),(10,50)
#   Workers sorted: [4,5,6,7]
#   Worker 4: unlock (2,10),(4,20) → best=20  total+=20
#   Worker 5: no new job unlocked  → best=20  total+=20
#   Worker 6: unlock (6,30)        → best=30  total+=30
#   Worker 7: no new job unlocked  → best=30  total+=30
#   Answer: 100
# ----------------------------------------------------------
def max_profit_assignment(difficulty: List[int],
                           profit:     List[int],
                           worker:     List[int]) -> int:
    """
    >>> max_profit_assignment([2,4,6,8,10],[10,20,30,40,50],[4,5,6,7])
    100
    >>> max_profit_assignment([85,47,57],[24,66,99],[40,25,25])
    0
    """
    jobs    = sorted(zip(difficulty, profit), key=lambda x: x[0])
    workers = sorted(worker)
    total   = 0
    best    = 0     # max profit achievable for current ability
    j       = 0     # jobs pointer

    for ability in workers:
        while j < len(jobs) and jobs[j][0] <= ability:
            best = max(best, jobs[j][1])
            j   += 1
        total += best

    return total


# ----------------------------------------------------------
# Greedy FAILS demo (unit-time profit greedy ≠ optimal for variable jobs)
# ----------------------------------------------------------
def greedy_wrong(startTime: List[int],
                 endTime:   List[int],
                 profit:    List[int]) -> int:
    """
    Naive: sort by profit desc, greedily pick non-conflicting jobs.
    Counter-example shows this is WRONG.
    """
    jobs = sorted(zip(startTime, endTime, profit),
                  key=lambda x: -x[2])    # sort by profit desc
    total    = 0
    schedule: List[Tuple] = []

    for s, e, p in jobs:
        # Check against all already selected jobs
        if all(e <= js or s >= je for js, je, _ in schedule):
            schedule.append((s, e, p))
            total += p

    return total


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Greedy FAILS Demo ===")
    s, e, p = [1, 2, 3], [3, 4, 5], [5, 8, 5]
    g_ans = greedy_wrong(s, e, p)
    dp_ans = job_scheduling(s, e, p)
    print(f"  Jobs: start={s}, end={e}, profit={p}")
    print(f"  Greedy: {g_ans}  DP: {dp_ans}")
    print(f"  {'✓ same' if g_ans==dp_ans else '✗ Greedy WRONG (DP gives better)'}\n")

    print("=" * 55)
    print("LC 1235 — Maximum Profit in Job Scheduling")
    print("=" * 55)
    cases_1235 = [
        ([1,2,3,3], [3,4,5,6],  [50,10,40,70],  120),
        ([1,2,3,4,6],[3,5,10,6,9],[20,20,100,70,60], 150),
        ([1,3,6,2], [2,5,19,100],[50,20,100,200], 250),
        ([1],       [2],         [5],              5),
    ]
    for s, e, p, exp in cases_1235:
        r = job_scheduling(s, e, p)
        print(f"  starts={s}: {r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("LC 826 — Most Profit Assigning Work")
    print("=" * 55)
    cases_826 = [
        ([2,4,6,8,10], [10,20,30,40,50], [4,5,6,7],   100),
        ([85,47,57],   [24,66,99],        [40,25,25],  0),
        ([13,37,58],   [4,90,96],         [34,73,45],  190),
    ]
    for d, p, w, exp in cases_826:
        r = max_profit_assignment(d, p, w)
        print(f"  difficulty={d}, workers={w}: profit={r}  {'✓' if r==exp else '✗'}")
