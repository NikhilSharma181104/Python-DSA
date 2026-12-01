# ============================================================
# Maximum Units on a Truck  (LeetCode 1710 - Easy)
# ============================================================
# boxTypes[i] = [numberOfBoxes_i, numberOfUnitsPerBox_i].
# Load at most `truckSize` boxes. Maximise total units.
#
# Greedy: sort by units per box descending.
# Take as many boxes of the highest-unit type as possible first.
#
# boxTypes=[[1,3],[2,2],[3,1]], truckSize=4
# Sort by units desc: [[1,3],[2,2],[3,1]]
# Take 1 box of type[0]: units=3, capacity_left=3
# Take 2 boxes of type[1]: units=3+4=7, capacity_left=1
# Take 1 box of type[2]: units=7+1=8, capacity_left=0
# Answer: 8
#
# Time: O(n log n)  Space: O(1)
# ============================================================

from typing import List


def maximum_units(box_types: List[List[int]], truck_size: int) -> int:
    """
    >>> maximum_units([[1,3],[2,2],[3,1]], 4)
    8
    >>> maximum_units([[5,10],[2,5],[4,7],[3,9]], 10)
    91
    """
    box_types.sort(key=lambda x: -x[1])   # sort by units/box descending
    total    = 0
    capacity = truck_size

    for boxes, units in box_types:
        if capacity <= 0:
            break
        take    = min(boxes, capacity)
        total  += take * units
        capacity -= take

    return total


if __name__ == "__main__":
    cases = [
        ([[1,3],[2,2],[3,1]], 4,  8),
        ([[5,10],[2,5],[4,7],[3,9]], 10, 91),
        ([[1,1]],             1,  1),
        ([[2,2]],             3,  4),   # only 2 boxes available
    ]
    for boxes, size, exp in cases:
        r = maximum_units([b[:] for b in boxes], size)
        print(f"  boxes={boxes}, truck={size} → {r}  {'✓' if r==exp else '✗'}")
