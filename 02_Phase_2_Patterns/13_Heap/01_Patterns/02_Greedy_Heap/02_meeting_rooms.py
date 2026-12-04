# ============================================================
# Meeting Rooms II  (LeetCode 253 - Medium)
# ============================================================
# Given intervals [start, end], find the minimum number of
# conference rooms required.
#
# intervals = [[0,30],[5,10],[15,20]]
#
# Sort by start time:
#   [0,30], [5,10], [15,20]
#
# Greedily assign to a room whose meeting ends soonest.
# Min-heap tracks end times of ongoing meetings.
#
#   Meeting [0,30]:  heap empty → new room  heap=[30]
#   Meeting [5,10]:  5 < 30 (no room free) → new room  heap=[10,30]
#   Meeting [15,20]: 15 > 10 (room free!)  → reuse  heap=[20,30]
#
#   Max rooms needed at any time = 2
#
# Time:  O(n log n)  — sort + n heap ops
# Space: O(n)
# ============================================================

import heapq
from typing import List


def min_meeting_rooms(intervals: List[List[int]]) -> int:
    if not intervals:
        return 0

    intervals.sort(key=lambda x: x[0])   # sort by start time

    # Min-heap of end times for ongoing meetings
    end_times = []

    for start, end in intervals:
        # If earliest-ending meeting has ended, reuse that room
        if end_times and end_times[0] <= start:
            heapq.heapreplace(end_times, end)   # pop old + push new (O(log n))
        else:
            heapq.heappush(end_times, end)       # need a new room

    return len(end_times)   # rooms in use = peak concurrent meetings


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print(min_meeting_rooms([[0, 30], [5, 10], [15, 20]]))  # 2
    print(min_meeting_rooms([[7, 10], [2, 4]]))              # 1 (no overlap)
    print(min_meeting_rooms([[1, 5], [2, 6], [3, 7]]))       # 3 (all overlap)
