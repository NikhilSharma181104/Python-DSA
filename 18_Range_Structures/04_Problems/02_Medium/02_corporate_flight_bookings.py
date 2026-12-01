# ============================================================
# Corporate Flight Bookings  (LeetCode 1109 - Medium)
# ============================================================
# bookings[i] = [first_i, last_i, seats_i] (1-indexed flights).
# Add seats_i to every flight in [first_i..last_i].
# Return total seats booked on each flight.
#
# Difference Array approach (O(n) — optimal for this problem):
#   diff[first] += seats
#   diff[last+1] -= seats
#   Prefix sum of diff gives the answer.
#
# bookings=[[1,2,10],[2,3,20],[2,5,25]], n=5:
#   diff = [0, 0, 0, 0, 0, 0]  (length n+1)
#   [1,2,10]:  diff[1]+=10, diff[3]-=10 → [0,10,0,-10,0,0]
#   [2,3,20]:  diff[2]+=20, diff[4]-=20 → [0,10,20,-10,-20,0]
#   [2,5,25]:  diff[2]+=25, diff[6]-=25 → [0,10,45,-10,-20,0]
#   prefix: [10, 55, 45, 25, 25] ✓
#
# Also solvable with Lazy Segment Tree (O(n + q log n)) —
# shown in 02_Segment_Tree/02_Lazy_Propagation.
#
# Time: O(n + q)  Space: O(n)
# ============================================================

from typing import List


def corp_flight_bookings(bookings: List[List[int]], n: int) -> List[int]:
    """
    >>> corp_flight_bookings([[1,2,10],[2,3,20],[2,5,25]], 5)
    [10, 55, 45, 25, 25]
    >>> corp_flight_bookings([[1,3,100],[2,4,10],[1,4,5]], 4)
    [105, 115, 115, 15]
    """
    diff = [0] * (n + 1)
    for first, last, seats in bookings:
        diff[first - 1] += seats        # convert to 0-indexed
        if last < n:
            diff[last]  -= seats

    result = diff[:n]
    for i in range(1, n):
        result[i] += result[i - 1]
    return result


if __name__ == "__main__":
    cases = [
        ([[1,2,10],[2,3,20],[2,5,25]], 5, [10,55,45,25,25]),
        ([[1,3,100],[2,4,10],[1,4,5]], 4, [105,115,115,15]),
        ([[1,1,1]], 1, [1]),
    ]
    for bookings, n, exp in cases:
        r = corp_flight_bookings(bookings, n)
        print(f"  bookings={bookings}, n={n}")
        print(f"  → {r}  {'✓' if r==exp else '✗'}\n")
