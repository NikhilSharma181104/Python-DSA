# ============================================================
# Assign Cookies  (LeetCode 455 - Easy)
# ============================================================
# Children have greed factors g[i] (minimum cookie size needed).
# Cookies have sizes s[j]. Each child gets at most one cookie.
# Maximise the number of content children.
#
# Greedy: sort both arrays. Use the smallest cookie that
# satisfies each child (greediest child first).
#
# g = [1,2,3]  s = [1,1]
# Sort g=[1,2,3]  s=[1,1]
# Child 1 (need 1): cookie 1 fits → content=1
# Child 2 (need 2): cookie 1 < 2  → skip
# No cookies left → answer: 1
#
# g = [1,2]  s = [1,2,3]
# Child 1 (need 1): cookie 1 → content=1
# Child 2 (need 2): cookie 2 → content=2
# Answer: 2
#
# Time: O(n log n + m log m)  Space: O(1)
# ============================================================

from typing import List


def find_content_children(g: List[int], s: List[int]) -> int:
    """
    >>> find_content_children([1,2,3], [1,1])
    1
    >>> find_content_children([1,2], [1,2,3])
    2
    >>> find_content_children([10,9,8,7], [5,6,7,8])
    2
    """
    g.sort()
    s.sort()
    child = cookie = 0

    while child < len(g) and cookie < len(s):
        if s[cookie] >= g[child]:   # cookie satisfies this child
            child += 1
        cookie += 1                 # move to next cookie regardless

    return child


if __name__ == "__main__":
    cases = [
        ([1,2,3], [1,1],   1),
        ([1,2],   [1,2,3], 2),
        ([10,9,8,7],[5,6,7,8], 2),
        ([1],     [],       0),
        ([],      [1,2],    0),
    ]
    for g, s, exp in cases:
        r = find_content_children(g[:], s[:])
        print(f"  g={g}, s={s} → {r}  {'✓' if r==exp else '✗'}")
