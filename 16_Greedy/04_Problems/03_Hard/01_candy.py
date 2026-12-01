# ============================================================
# Candy  (LeetCode 135 - Hard)
# ============================================================
# n children with ratings. Distribute minimum candies such that:
#   1. Each child gets at least 1 candy.
#   2. Children with higher rating than their neighbours get more candies.
#
# Two-pass greedy:
#   Pass 1 (L→R): if ratings[i] > ratings[i-1] → candy[i] = candy[i-1]+1
#   Pass 2 (R→L): if ratings[i] > ratings[i+1] → candy[i] = max(candy[i], candy[i+1]+1)
#
# ratings = [1,0,2]
#   Init:   [1,1,1]
#   L→R:    [1,1,2] (2>0 no; 0<1 no; 2>0 yes→ no wait ratings[2]=2>ratings[1]=0 → candy[2]=2)
#   Actually L→R: i=1: 0<1 no; i=2: 2>0 → candy[2]=candy[1]+1=2
#   candy=[1,1,2]
#   R→L: i=1: 0<2 no; i=0: 1>0 → candy[0]=max(1,candy[1]+1)=2
#   candy=[2,1,2] → sum=5
#
# ratings = [1,2,87,87,87,2,1]
#   L→R: [1,2,3,1,1,1,1] (87=87: no increase)
#   R→L: i=5: 2>1 → candy[5]=max(1,2)=2
#        i=4: 87>2 → candy[4]=max(1,3)=3
#        i=3: 87=87 no
#        i=2: 87=87 no (still stays 3, but no)
#        i=1: 2<87 no
#        i=0: 1<2 no
#   candy=[1,2,3,1,3,2,1] → sum=13
#
# Time: O(n)  Space: O(n)
# ============================================================

from typing import List


def candy(ratings: List[int]) -> int:
    """
    >>> candy([1,0,2])
    5
    >>> candy([1,2,2])
    4
    >>> candy([1,2,87,87,87,2,1])
    13
    >>> candy([1])
    1
    """
    n       = len(ratings)
    candies = [1] * n

    # Pass 1: left to right
    for i in range(1, n):
        if ratings[i] > ratings[i-1]:
            candies[i] = candies[i-1] + 1

    # Pass 2: right to left
    for i in range(n-2, -1, -1):
        if ratings[i] > ratings[i+1]:
            candies[i] = max(candies[i], candies[i+1] + 1)

    return sum(candies)


if __name__ == "__main__":
    cases = [
        ([1,0,2],           5),
        ([1,2,2],           4),
        ([1,2,87,87,87,2,1],13),
        ([1],               1),
        ([1,3,2,2,1],       7),
        ([1,2,3,4,5],       15),
        ([5,4,3,2,1],       15),
    ]
    for ratings, exp in cases:
        r = candy(ratings[:])
        print(f"  {ratings} → {r}  {'✓' if r==exp else '✗'}")
