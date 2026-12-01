# ============================================================
# Meeting Rooms I & II
# ============================================================
# LC 252: Can one person attend all meetings? (Easy)
# → Any overlap? Sort by start, check if start[i] < end[i-1].
#
# LC 253: Minimum conference rooms required. (Medium)
# → Max simultaneous meetings at any moment.
#
# Two approaches:
#   A) Two-pointer on sorted starts/ends  O(n log n) / O(n)
#   B) Min-heap of end times              O(n log n) / O(n)
#
# CRITICAL difference from Minimum Platforms:
#   Rooms: use  <  (meeting ending at T frees room before T+ε start)
#   Trains: use <= (arriving train needs platform even at exact departure)
#
# Trace LC 253 — [[0,30],[5,10],[15,20]]:
#   starts=[0,5,15]  ends=[10,20,30]
#   i=0 j=0: 0  < 10 → rooms=1(max=1) i++
#   i=1 j=0: 5  < 10 → rooms=2(max=2) i++
#   i=2 j=0: 15 >= 10→ rooms=1, j++
#   i=2 j=1: 15 < 20 → rooms=2(max=2) i++
#   Answer: 2
#
# Time: O(n log n)  Space: O(n)
# ============================================================

import heapq
from typing import List


# ----------------------------------------------------------
# LC 252: Meeting Rooms I — can one person attend all?  (Easy)
# ----------------------------------------------------------
def can_attend_all(intervals: List[List[int]]) -> bool:
    """
    Return True if no two meetings overlap.

    >>> can_attend_all([[0,30],[5,10],[15,20]])
    False
    >>> can_attend_all([[7,10],[2,4]])
    True
    >>> can_attend_all([])
    True
    """
    intervals.sort(key=lambda x: x[0])
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i-1][1]:   # overlap
            return False
    return True


# ----------------------------------------------------------
# LC 253: Meeting Rooms II — Approach A: Two-Pointer  (Medium)
# ----------------------------------------------------------
def min_meeting_rooms_two_pointer(intervals: List[List[int]]) -> int:
    """
    >>> min_meeting_rooms_two_pointer([[0,30],[5,10],[15,20]])
    2
    >>> min_meeting_rooms_two_pointer([[7,10],[2,4]])
    1
    >>> min_meeting_rooms_two_pointer([[1,5],[8,9],[2,6]])
    2
    """
    if not intervals:
        return 0

    starts = sorted(i[0] for i in intervals)
    ends   = sorted(i[1] for i in intervals)

    rooms     = 0
    max_rooms = 0
    j         = 0

    for start in starts:
        if start < ends[j]:    # room still occupied (< not <=)
            rooms    += 1
            max_rooms = max(max_rooms, rooms)
        else:
            j += 1             # a room freed; reuse it (no net change)

    return max_rooms


# ----------------------------------------------------------
# LC 253: Meeting Rooms II — Approach B: Min-Heap  (Medium)
# ----------------------------------------------------------
def min_meeting_rooms_heap(intervals: List[List[int]]) -> int:
    """
    Min-heap stores end times of ongoing meetings.
    If earliest ending meeting frees before current start → reuse room.

    >>> min_meeting_rooms_heap([[0,30],[5,10],[15,20]])
    2
    >>> min_meeting_rooms_heap([[2,15],[36,45],[9,29],[16,23],[4,9]])
    2
    """
    if not intervals:
        return 0

    intervals = sorted(intervals, key=lambda x: x[0])
    heap: List[int] = []   # min-heap of end times

    for start, end in intervals:
        if heap and heap[0] <= start:     # earliest room freed by start time
            heapq.heapreplace(heap, end)  # reuse that room
        else:
            heapq.heappush(heap, end)     # new room needed

    return len(heap)


# ----------------------------------------------------------
# LC 2402: Meeting Rooms III — which room hosts most meetings? (Hard)
# ----------------------------------------------------------
# n rooms (0-indexed). Meetings processed in start-time order.
# Each meeting uses the lowest-indexed available room.
# If no room free, meeting is delayed until earliest room frees.
# Return the room that hosts the most meetings (lowest index on tie).
#
# Approach:
#   available: min-heap of (room_id) — free rooms, ordered by id
#   occupied:  min-heap of (end_time, room_id)
#
# For each meeting (start, end):
#   1. Free all rooms that ended <= start (move to available).
#   2. If available not empty: pick lowest room_id, assign meeting.
#   3. Else: wait for earliest occupied room to free; delay meeting
#      by (free_time - start); pick that room.
# ----------------------------------------------------------
def most_booked(n: int, meetings: List[List[int]]) -> int:
    """
    >>> most_booked(2, [[0,10],[1,5],[2,7],[3,4]])
    0
    >>> most_booked(3, [[1,20],[2,10],[3,5],[4,9],[6,8]])
    1
    """
    meetings.sort()
    count     = [0] * n
    available = list(range(n))          # min-heap of free room ids
    heapq.heapify(available)
    occupied: List[List[int]] = []      # (end_time, room_id)

    for start, end in meetings:
        # Free rooms that ended by current start
        while occupied and occupied[0][0] <= start:
            _, room = heapq.heappop(occupied)
            heapq.heappush(available, room)

        if available:
            room = heapq.heappop(available)
            heapq.heappush(occupied, [end, room])
        else:
            # Wait for earliest room to free
            free_time, room = heapq.heappop(occupied)
            duration = end - start
            heapq.heappush(occupied, [free_time + duration, room])

        count[room] += 1

    return count.index(max(count))


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("LC 252 — Can One Person Attend All Meetings?")
    print("=" * 55)
    cases_252 = [
        ([[0,30],[5,10],[15,20]], False),
        ([[7,10],[2,4]],          True),
        ([],                      True),
        ([[1,2],[2,3]],           True),   # touching, not overlapping
    ]
    for ivs, exp in cases_252:
        r = can_attend_all([x[:] for x in ivs])
        print(f"  {ivs} → {r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("LC 253 — Minimum Meeting Rooms")
    print("=" * 55)
    cases_253 = [
        ([[0,30],[5,10],[15,20]],            2),
        ([[7,10],[2,4]],                     1),
        ([[1,5],[8,9],[2,6]],                2),
        ([[2,15],[36,45],[9,29],[16,23],[4,9]], 2),
    ]
    for ivs, exp in cases_253:
        r1 = min_meeting_rooms_two_pointer([x[:] for x in ivs])
        r2 = min_meeting_rooms_heap([x[:] for x in ivs])
        match = r1 == exp and r2 == exp
        print(f"  {ivs}")
        print(f"    two-ptr={r1}  heap={r2}  expected={exp}  {'✓' if match else '✗'}")

    print("\n" + "=" * 55)
    print("LC 2402 — Meeting Rooms III")
    print("=" * 55)
    cases_2402 = [
        (2, [[0,10],[1,5],[2,7],[3,4]], 0),
        (3, [[1,20],[2,10],[3,5],[4,9],[6,8]], 1),
    ]
    for n, meetings, exp in cases_2402:
        r = most_booked(n, [m[:] for m in meetings])
        print(f"  n={n}, meetings={meetings} → room {r}  {'✓' if r==exp else '✗'}")
