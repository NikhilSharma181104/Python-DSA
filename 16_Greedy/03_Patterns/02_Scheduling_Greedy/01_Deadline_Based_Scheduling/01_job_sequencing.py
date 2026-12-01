# ============================================================
# Job Sequencing with Deadlines — Deadline-Based Scheduling
# ============================================================
# n jobs each with a deadline d[i] and profit p[i].
# Every job takes exactly 1 time unit.
# Schedule to MAXIMISE total profit before deadlines.
#
# Greedy: sort by profit desc. For each job, place in the
#         LATEST free slot <= its deadline.
#
# Jobs: [('a',100,2),('b',19,1),('c',27,2),('d',25,1),('e',15,3)]
# Sorted: a(100,2), c(27,2), d(25,1), b(19,1), e(15,3)
# Slots [1..3]:
#   a → slot 2:  [_, a, _]
#   c → slot 1:  [c, a, _]
#   d → d=1 taken → skip
#   b → d=1 taken → skip
#   e → slot 3:  [c, a, e]
# Total profit = 100 + 27 + 15 = 142
#
# Naive O(n²) — scan from deadline downward for a free slot
# DSU   O(n log n) — Union-Find jumps instantly to latest free slot
# ============================================================

from typing import List, Optional, Tuple


# ----------------------------------------------------------
# Job data class
# ----------------------------------------------------------
class Job:
    def __init__(self, job_id: str, deadline: int, profit: int):
        self.id       = job_id
        self.deadline = deadline
        self.profit   = profit

    def __repr__(self) -> str:
        return f"Job({self.id!r}, d={self.deadline}, p={self.profit})"


# ----------------------------------------------------------
# Naive O(n²) implementation
# ----------------------------------------------------------
def job_sequencing_naive(jobs: List[Job]) -> Tuple[int, List[str]]:
    """
    Returns (total_profit, list_of_scheduled_job_ids in slot order).
    """
    jobs     = sorted(jobs, key=lambda j: -j.profit)
    max_d    = max(j.deadline for j in jobs)
    slots: List[Optional[str]] = [None] * (max_d + 1)  # slots[1..max_d]
    profit   = 0
    selected = []

    for job in jobs:
        # Try slots from deadline down to 1
        for slot in range(job.deadline, 0, -1):
            if slots[slot] is None:
                slots[slot] = job.id
                profit      += job.profit
                selected.append(job.id)
                break

    # Return in time-slot order (skip None)
    ordered = [slots[s] for s in range(1, max_d + 1) if slots[s]]
    return profit, ordered


# ----------------------------------------------------------
# DSU (Union-Find) O(n log n) implementation
# ----------------------------------------------------------
class _SlotDSU:
    def __init__(self, max_slot: int):
        self.parent = list(range(max_slot + 1))

    def find(self, x: int) -> int:
        """Return latest free slot <= x."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def use(self, x: int) -> None:
        """Mark slot x as used; redirect to find(x-1)."""
        self.parent[x] = self.find(x - 1)


def job_sequencing_dsu(jobs: List[Job]) -> Tuple[int, List[str]]:
    """
    Same contract as job_sequencing_naive but O(n log n).
    """
    jobs  = sorted(jobs, key=lambda j: -j.profit)
    max_d = max(j.deadline for j in jobs)
    dsu   = _SlotDSU(max_d)
    profit   = 0
    selected = []

    for job in jobs:
        slot = dsu.find(job.deadline)
        if slot > 0:
            dsu.use(slot)
            profit    += job.profit
            selected.append(job.id)

    return profit, selected


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Job Sequencing with Deadlines ===\n")

    jobs = [
        Job('a', 2, 100),
        Job('b', 1, 19),
        Job('c', 2, 27),
        Job('d', 1, 25),
        Job('e', 3, 15),
    ]
    print(f"Jobs: {jobs}\n")

    p1, s1 = job_sequencing_naive(list(jobs))
    p2, s2 = job_sequencing_dsu(list(jobs))
    print(f"  Naive : profit={p1}, schedule={s1}")
    print(f"  DSU   : profit={p2}, schedule={s2}")
    print(f"  Match : {'✓' if p1==p2 else '✗'}\n")

    print("=== Additional Test Cases ===")
    cases = [
        [Job('J1',4,20),Job('J2',1,10),Job('J3',1,40),Job('J4',1,30)],
        [Job('A',2,50), Job('B',2,10), Job('C',1,20), Job('D',1,30)],
    ]
    expected = [60, 80]
    for jobs_case, exp in zip(cases, expected):
        p_n, _ = job_sequencing_naive(list(jobs_case))
        p_d, _ = job_sequencing_dsu(list(jobs_case))
        print(f"  Naive={p_n}  DSU={p_d}  Expected={exp}  "
              f"{'✓' if p_n==exp and p_d==exp else '✗'}")

    print("\n=== Edge Cases ===")
    # All jobs with same deadline = 1 (only the best can be scheduled)
    same_d = [Job('x',1,10), Job('y',1,30), Job('z',1,20)]
    p, s = job_sequencing_dsu(same_d)
    print(f"  All d=1: profit={p}, schedule={s}  {'✓' if p==30 else '✗'}")

    # Single job
    single = [Job('only', 5, 99)]
    p, s = job_sequencing_naive(single)
    print(f"  Single job: profit={p}  {'✓' if p==99 else '✗'}")
