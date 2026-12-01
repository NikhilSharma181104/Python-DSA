"""
Asteroid Collision
LeetCode 735 — https://leetcode.com/problems/asteroid-collision/

Positive = right moving, Negative = left moving.
Same direction? No collision. Opposite? Smaller explodes.
Equal size? Both explode.

Input:  [5, 10, -5]         → [5, 10]  (10 > 5, -5 explodes)
Input:  [8, -8]             → []       (equal, both explode)
Input:  [10, 2, -5]         → [10]     (2 explodes, then -5 < 10, -5 explodes)
Input:  [-2, -1, 1, 2]      → [-2,-1,1,2] (no collision — going away)

Approach: Stack
  - Positive asteroid → push
  - Negative asteroid → check top of stack for collision

Time: O(n), Space: O(n)
"""

def asteroid_collision(asteroids):
    """
    stack mein right-moving (positive) asteroids rakho.
    Negative asteroid aane pe:
      - stack empty ya top negative → push (no collision)
      - top positive:
          abs(top) > abs(asteroid) → asteroid explodes, break
          abs(top) < abs(asteroid) → top explodes, continue
          abs(top) == abs(asteroid)→ dono explode

    Time: O(n), Space: O(n)
    """
    stack = []

    for ast in asteroids:
        destroyed = False

        while stack and ast < 0 and stack[-1] > 0:
            if stack[-1] < abs(ast):
                stack.pop()   # top explodes, current asteroid survives
                continue
            elif stack[-1] == abs(ast):
                stack.pop()   # both explode
                destroyed = True
                break
            else:
                destroyed = True   # current asteroid explodes
                break

        if not destroyed:
            stack.append(ast)

    return stack


# ============================================
# TRACE
# ============================================

print("--- Trace: [10, 2, -5] ---")
asteroids = [10, 2, -5]
stack = []
for ast in asteroids:
    destroyed = False
    print(f"  ast={ast}, stack={stack}", end="")
    while stack and ast < 0 and stack[-1] > 0:
        if stack[-1] < abs(ast):
            top = stack.pop()
            print(f" → {top} explodes", end="")
        elif stack[-1] == abs(ast):
            stack.pop()
            destroyed = True
            print(f" → both explode", end="")
            break
        else:
            destroyed = True
            print(f" → {ast} explodes", end="")
            break
    if not destroyed:
        stack.append(ast)
        print(f" → push {ast}")
    else:
        print()
print(f"  Result: {stack}")


# ============================================
# TESTS
# ============================================

print("\n--- Asteroid Collision ---")
print(asteroid_collision([5, 10, -5]))      # [5, 10]
print(asteroid_collision([8, -8]))          # []
print(asteroid_collision([10, 2, -5]))      # [10]
print(asteroid_collision([-2, -1, 1, 2]))  # [-2,-1,1,2]
print(asteroid_collision([1, -2, 2, -1]))  # [-2, 1]   wait: 1 explodes by -2, then 2 vs -1: 2 survives
