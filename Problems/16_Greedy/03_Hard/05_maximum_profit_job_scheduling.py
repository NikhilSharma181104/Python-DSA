# ============================================================
# Maximum Profit in Job Scheduling  (LeetCode 1235 - Hard)
# ============================================================
# See 03_Patterns/02_Scheduling_Greedy/02_profit_selection.py for full explanation.
#
# Jobs: (startTime[i], endTime[i], profit[i]). Non-overlapping subset.
# Maximise total profit.
#
# DP + Binary Search (Weighted Interval Scheduling):
#   Sort by end time.
#   dp[i] = max profit from first i jobs.
#   For each job i:
#     Skip: dp[i] = dp[i-1]
#     Take: dp[i] = profit[i] + dp[k]
#           where k = rightmost job ending <= start[i] (binary search)
#
# starts=[1,2,3,3], ends=[3,4,5,6], profits=[50,10,40,70]
# Sort by end: (1,3,50),(2,4,10),(3,5,40),(3,6,70)
# ends=[0,3,4,5,6]  (sentinel 0)
# dp[1]=50, dp[2]=50, dp[3]=90, dp[4]=120
# Answer: 120
#
# Time: O(n log n)  Space: O(n)
# ============================================================

from bisect import bisect_right
from typing import List


def job_scheduling(startTime: List[int],
                   endTime:   List[int],
                   profit:    List[int]) -> int:
    """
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
    ends = [0]   # sentinel

    for i, (s, e, p) in enumerate(jobs):
        k       = bisect_right(ends, s) - 1
        dp[i+1] = max(dp[i], dp[k] + p)
        ends.append(e)

    return dp[n]


if __name__ == "__main__":
    cases = [
        ([1,2,3,3],   [3,4,5,6],  [50,10,40,70],  120),
        ([1,2,3,4,6], [3,5,10,6,9],[20,20,100,70,60], 150),
        ([1,3,6,2],   [2,5,19,100],[50,20,100,200], 250),
        ([1],         [2],         [5],              5),
    ]
    for s, e, p, exp in cases:
        r = job_scheduling(s, e, p)
        print(f"  starts={s}: {r}  {'✓' if r==exp else '✗'}")
