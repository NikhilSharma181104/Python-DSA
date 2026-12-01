# ============================================================
# Flood Fill
# ============================================================
# Given a 2D image grid, a starting pixel (sr, sc), and a
# new color, fill the connected region of the same original
# color with the new color (like a paint bucket tool).
#
# image:
#   1 1 1
#   1 1 0
#   1 0 1
#
# flood_fill(image, sr=1, sc=1, color=2):
#   2 2 2
#   2 2 0
#   2 0 1
#
# Approach: recursive DFS from (sr, sc)
#   - If out of bounds, wrong color, or already filled → return
#   - Fill current cell → recurse in 4 directions → backtrack not needed
#     (no undo — we want the fill to persist)
#
# Time:  O(m * n)  — each cell visited at most once
# Space: O(m * n)  — recursion depth in worst case (snake-shaped region)
# ============================================================

from typing import List


def flood_fill(image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
    original_color = image[sr][sc]

    # Edge case: already the target color (avoid infinite recursion)
    if original_color == color:
        return image

    def dfs(r: int, c: int) -> None:
        # Out of bounds
        if r < 0 or r >= len(image) or c < 0 or c >= len(image[0]):
            return
        # Different color — not part of this region
        if image[r][c] != original_color:
            return

        image[r][c] = color   # fill

        dfs(r + 1, c)   # down
        dfs(r - 1, c)   # up
        dfs(r, c + 1)   # right
        dfs(r, c - 1)   # left

    dfs(sr, sc)
    return image


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    image = [
        [1, 1, 1],
        [1, 1, 0],
        [1, 0, 1]
    ]
    print("Original:")
    for row in image:
        print(" ", row)

    result = flood_fill(image, 1, 1, 2)
    print("\nAfter flood_fill(sr=1, sc=1, color=2):")
    for row in result:
        print(" ", row)
    # [[2,2,2],[2,2,0],[2,0,1]]
