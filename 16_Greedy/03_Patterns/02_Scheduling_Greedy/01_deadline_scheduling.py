# ============================================================
# Deadline-Based Job Scheduling
# ============================================================
# Each job has a profit and a deadline (must finish by slot d).
# Every job takes exactly 1 unit of time.
# Goal: maximise total profit.
#
# Greedy: sort by profit descending.
# For each job, place it in the LATEST available slot <= deadline.
# (Latest slot first → saves earlier slots for tighter deadlines.)
#
# Jobs: [('a',100,2),('b',19,1),('c',27,2),('d',25,1),('e',15,3)]
# Sorted by profit: a(100,2), c(27,2), d(25,1), b(19,1), e(15,3)
#
# Slots: [_, _, _]  (indices 1..3)
# 'a'(d=2): try slot 2 → free  →  [_, a, _]  profit=100
# 'c'(d=2): try slot 2 → taken, try 1 → [c, a, _]  profit=127
# 'd'(d=1): try slot 1 → taken → skip
# 'b'(d=1): try slot 1 → taken → skip
# 'e'(d=3): try slot 3 → free  →  [c, a, e]  profit=142
#
# Naive:        O(n²)      — scan from deadline down to 1
# Union-Find:   O(n log n) — find() jumps to latest free slot instantly
# ============================================================

from typing import List, Tuple


# ----------------------------------------------------------
# Approach 1: Naive O(n²)
# ----------------------------------------------------------
def job_sequencing_naive(
        jobs: List[Tuple]) -> Tuple[int, List[str]]:
    """
    jobs: list of (job_id, profit, deadline)
    Returns (total_profit, scheduled_job_ids in slot order)
    """
    jobs     = sorted(jobs, key=lambda x: -x[1])   # profit desc
    max_d    = max(d for _, _, d in jobs)
    slots    = [None] * (max_d + 1)                 # slots[1..max_d]
    profit   = 0
    selected = []

    for job_id, p, deadline in jobs:
        for slot in range(deadline, 0, -1):         # scan from latest to 1
            if slots[slot] is None:
                slots[slot] = job_id
                profit      += p
                selected.append(job_id)
                break

    return profit, selected


# ----------------------------------------------------------
# Approach 2: Union-Find (DSU) O(n log n)
# ----------------------------------------------------------
# Each slot x stores a pointer to the next available slot <= x.
# find(x) → latest free slot <= x  (path-compressed)
# use_slot(x) → mark x used, point it to find(x-1)
# ----------------------------------------------------------
class _SlotDSU:
    """Union-Find over time slots 0..max_deadline."""
    def __init__(self, n: int):
        self.parent = list(range(n + 1))

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])   # path compression
        return self.parent[x]

    def use(self, x: int) -> None:
        """Mark slot x as used — redirect to find(x-1)."""
        self.parent[x] = self.find(x - 1)


def job_sequencing_dsu(
        jobs: List[Tuple]) -> Tuple[int, List[str]]:
    """
    Same contract as job_sequencing_naive but O(n log n).
    """
    jobs  = sorted(jobs, key=lambda x: -x[1])   # profit desc
    max_d = max(d for _, _, d in jobs)
    dsu   = _SlotDSU(max_d)
    profit   = 0
    selected = []

    for job_id, p, deadline in jobs:
        slot = dsu.find(deadline)      # latest free slot <= deadline
        if slot > 0:
            dsu.use(slot)
            profit    += p
            selected.append(job_id)

    return profit, selected


# ----------------------------------------------------------
# Variant: return number of jobs done (classic GFG version)
# ----------------------------------------------------------
def job_sequencing_count(jobs: List[Tuple]) -> Tuple[int, int]:
    """
    Returns (num_jobs_done, total_profit).
    jobs: list of (job_id, deadline, profit)  ← GFG order
    """
    jobs  = sorted(jobs, key=lambda x: -x[2])   # profit desc
    max_d = max(d for _, d, _ in jobs)
    slots = [False] * (max_d + 1)
    count = 0
    total = 0

    for job_id, deadline, profit in jobs:
        for slot in range(min(max_d, deadline), 0, -1):
            if not slots[slot]:
                slots[slot] = True
                count      += 1
                total      += profit
                break

    return count, total


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    jobs = [('a', 100, 2), ('b', 19, 1), ('c', 27, 2),
            ('d', 25,  1), ('e', 15, 3)]

    p1, s1 = job_sequencing_naive(jobs)
    p2, s2 = job_sequencing_dsu(jobs)
    print("=== Job Sequencing ===")
    print(f"  Naive: profit={p1}, jobs={s1}")
    print(f"  DSU:   profit={p2}, jobs={s2}")
    print(f"  Match: {'✓' if p1==p2 else '✗'}\n")

    jobs2 = [('a',20,1),('b',15,2),('c',10,1),('d',5,3),('e',1,3)]
    p1, s1 = job_sequencing_naive(jobs2)
    p2, s2 = job_sequencing_dsu(jobs2)
    print(f"  Naive: profit={p1}, jobs={s1}")
    print(f"  DSU:   profit={p2}, jobs={s2}")
    print(f"  Match: {'✓' if p1==p2 else '✗'}\n")

    # GFG variant
    print("=== Count Variant ===")
    gfg_jobs = [('J1', 2, 100), ('J2', 1, 19), ('J3', 2, 27), ('J4', 1, 25)]
    num, total = job_sequencing_count(gfg_jobs)
    print(f"  Jobs done={num}, total profit={total}")

    # Edge cases
    print("\n=== Edge Cases ===")
    single = [('x', 50, 1)]
    p, s = job_sequencing_naive(single)
    print(f"  Single job: profit={p}, scheduled={s}  {'✓' if p==50 else '✗'}")

    all_same_deadline = [('a',5,1),('b',10,1),('c',3,1)]
    p, s = job_sequencing_dsu(all_same_deadline)
    print(f"  All d=1: profit={p}, scheduled={s}  {'✓' if p==10 else '✗'}")
