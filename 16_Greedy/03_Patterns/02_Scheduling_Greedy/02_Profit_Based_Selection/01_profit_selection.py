# ============================================================
# Profit-Based Selection
# ============================================================
# Unlike unit-time job scheduling, here jobs have arbitrary
# start times, end times, and profits — jobs cannot overlap.
# Goal: choose a non-overlapping subset of jobs to maximise
# total profit.  This is "Weighted Interval Scheduling".
#
# DP + Binary Search approach:
#   1. Sort jobs by end time.
#   2. dp[i] = max profit considering first i jobs.
#   3. For each job i:
#        Option A: skip  → dp[i] = dp[i-1]
#        Option B: take  → dp[i] = profit[i] + dp[last_non_overlapping]
#      where last_non_overlapping = latest job j where end[j] <= start[i]
#      (found with binary search on sorted end array).
#   4. Return dp[n].
#
# Trace — jobs = [(1,2,50),(3,5,20),(6,19,100),(2,100,200)]:
#   Sort by end: [(1,2,50),(3,5,20),(6,19,100),(2,100,200)]
#   ends (with sentinel 0): [0,2,5,19,100]
#   dp[0]=0
#   (1,2,50):    bisect_right([0],1)=1 → dp[1-1]=dp[0]=0  → dp[1]=max(0,0+50)=50
#   (3,5,20):    bisect_right([0,2],3)=2 → dp[2-1]=dp[1]=50 → dp[2]=max(50,50+20)=70
#   (6,19,100):  bisect_right([0,2,5],6)=3 → dp[3-1]=dp[2]=70 → dp[3]=max(70,70+100)=170
#   (2,100,200): bisect_right([0,2,5,19],2)=2 → dp[2-1]=dp[1]=50 → dp[4]=max(170,50+200)=250
#   Answer: 250
#
# Time: O(n log n)  |  Space: O(n)
# ============================================================

from typing import List
from bisect import bisect_right


# ----------------------------------------------------------
# LeetCode 1235: Maximum Profit in Job Scheduling  (Hard)
# ----------------------------------------------------------
def job_scheduling(startTime: List[int],
                   endTime:   List[int],
                   profit:    List[int]) -> int:
    """
    Non-overlapping jobs, each defined by (start, end, profit).
    Return maximum profit achievable.

    >>> job_scheduling([1,2,3,3],[3,4,5,6],[50,10,40,70])
    120
    >>> job_scheduling([1,2,3,4,6],[3,5,10,6,9],[20,20,100,70,60])
    150
    >>> job_scheduling([1,3,6,2],[2,5,19,100],[50,20,100,200])
    250
    """
    # Sort by end time
    jobs = sorted(zip(startTime, endTime, profit), key=lambda x: x[1])
    n    = len(jobs)

    dp   = [0] * (n + 1)       # dp[i] = max profit using first i jobs
    ends = [0]                  # ends[i] = end time of jobs[i-1]; sentinel at 0

    for i, (s, e, p) in enumerate(jobs):
        # Binary search: find latest job ending <= start of current
        k      = bisect_right(ends, s) - 1      # maps to dp index
        dp[i+1] = max(dp[i], dp[k] + p)
        ends.append(e)

    return dp[n]


# ----------------------------------------------------------
# LeetCode 826: Most Profit Assigning Work  (Medium)
# ----------------------------------------------------------
# Workers have abilities. Jobs have difficulty and profit.
# Each worker can do at most ONE job (difficulty <= ability).
# Maximise TOTAL profit across all workers.
#
# Greedy:
#   Sort jobs by difficulty; sort workers by ability.
#   Use a pointer through jobs tracking best profit unlocked so far.
#   Each worker earns best_profit for jobs they can do.
#
# Trace — difficulty=[2,4,6,8,10], profit=[10,20,30,40,50], worker=[4,5,6,7]:
#   Jobs sorted: (2,10),(4,20),(6,30),(8,40),(10,50)
#   Workers sorted: [4,5,6,7]
#   Worker 4: unlock (2,10),(4,20) → best=20  total=20
#   Worker 5: no new unlock → best=20          total=40
#   Worker 6: unlock (6,30) → best=30          total=70
#   Worker 7: no new unlock → best=30          total=100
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
    best    = 0     # best profit unlocked so far
    j       = 0     # pointer into jobs

    for ability in workers:
        # Unlock all jobs this worker can do
        while j < len(jobs) and jobs[j][0] <= ability:
            best = max(best, jobs[j][1])
            j   += 1
        total += best

    return total


# ----------------------------------------------------------
# Variant: Weighted Job Scheduling — return selected jobs
# ----------------------------------------------------------
def job_scheduling_with_jobs(
        startTime: List[int],
        endTime:   List[int],
        profit:    List[int]) -> tuple:
    """
    Returns (max_profit, list_of_selected_job_indices_sorted_by_end).
    Uses backtracking through the dp array to reconstruct the schedule.
    """
    jobs = sorted(enumerate(zip(startTime, endTime, profit)),
                  key=lambda x: x[1][1])   # sort by end

    indices = [orig_i for orig_i, _ in jobs]
    jobs    = [data for _, data in jobs]
    n       = len(jobs)

    dp   = [0] * (n + 1)
    ends = [0]
    ks   = [0] * (n + 1)   # store k for backtracking

    for i, (s, e, p) in enumerate(jobs):
        k       = bisect_right(ends, s) - 1
        ks[i+1] = k
        if dp[k] + p > dp[i]:
            dp[i+1] = dp[k] + p
        else:
            dp[i+1] = dp[i]
        ends.append(e)

    # Backtrack to find selected jobs
    selected_orig = []
    i = n
    while i > 0:
        k = ks[i]
        if dp[i] != dp[i-1]:   # job i-1 was taken
            selected_orig.append(indices[i-1])
            i = k
        else:
            i -= 1

    selected_orig.reverse()
    return dp[n], selected_orig


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("LC 1235 — Maximum Profit in Job Scheduling")
    print("=" * 55)
    cases_1235 = [
        ([1,2,3,3], [3,4,5,6],  [50,10,40,70], 120),
        ([1,2,3,4,6],[3,5,10,6,9],[20,20,100,70,60], 150),
        ([1,3,6,2], [2,5,19,100],[50,20,100,200], 250),
    ]
    for s, e, p, exp in cases_1235:
        r = job_scheduling(s, e, p)
        print(f"  starts={s}: {r}  {'✓' if r==exp else '✗'}")

    print("\n  — With job reconstruction —")
    s, e, p = [1,2,3,3], [3,4,5,6], [50,10,40,70]
    profit, sel = job_scheduling_with_jobs(s, e, p)
    print(f"  Profit={profit}, selected job indices (orig order)={sel}")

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
        print(f"  workers={w}: profit={r}  {'✓' if r==exp else '✗'}")
