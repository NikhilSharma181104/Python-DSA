# ============================================================
# My Calendar I  (LeetCode 729 - Medium)
# ============================================================
# Implement a calendar that accepts bookings [start, end).
# Reject a booking if it causes a DOUBLE booking (any overlap).
# Return True if the booking is accepted, False otherwise.
#
# Sorted list + bisect approach:
#   Maintain a sorted list of (start, end) intervals.
#   For new [s, e): find the position it would be inserted.
#   Check: does it overlap the interval just before? just after?
#   Overlap iff s < prev_end  OR  e > next_start.
#
# Simpler O(n) per booking: scan all existing bookings.
# O(log n) per booking: sorted list with bisect.
#
# Also solvable with a Segment Tree over [0..10^9) for
# O(log(10^9)) per operation — see MyCalendarThree.
#
# Time: O(n log n) total (n bookings, O(log n) each)
# ============================================================

from sortedcontainers import SortedList
from bisect import bisect_left, insort
from typing import List


class MyCalendar:
    """
    >>> mc = MyCalendar()
    >>> mc.book(10,20)
    True
    >>> mc.book(15,25)
    False
    >>> mc.book(20,30)
    True
    """
    def __init__(self):
        # Store (start, end) sorted by start
        self._calendar: List = []

    def book(self, start: int, end: int) -> bool:
        # Binary search for position
        lo, hi = 0, len(self._calendar)
        # Find first booking with start >= current start
        idx = bisect_left(self._calendar, (start,))

        # Check overlap with next booking (idx)
        if idx < len(self._calendar):
            nxt_start, nxt_end = self._calendar[idx]
            if start < nxt_end and end > nxt_start:
                return False

        # Check overlap with previous booking (idx - 1)
        if idx > 0:
            prev_start, prev_end = self._calendar[idx - 1]
            if start < prev_end and end > prev_start:
                return False

        insort(self._calendar, (start, end))
        return True


if __name__ == "__main__":
    mc = MyCalendar()
    ops = [(10,20,True),(15,25,False),(20,30,True),(5,10,True),(10,15,False)]
    for s, e, exp in ops:
        r = mc.book(s, e)
        print(f"  book({s},{e}) = {r}  {'✓' if r==exp else '✗'}")
