"""
Floyd's Algorithm — Mathematical Proof (Detailed)
Why does resetting slow to head and moving both 1 step find the cycle start?

This file is a deep-dive into the math behind Floyd's algorithm.
No executable algorithm — pure explanation with diagrams.
"""

# ============================================
# SETUP (for illustration)
# ============================================

"""
Linked List with cycle:

  0 → 1 → 2 → 3 → 4 → 5
              ↑           ↓
              8 ← 7 ← 6 ←

  Variables:
    F = distance from HEAD to CYCLE START  (= 2, nodes 0,1,2)
    C = CYCLE LENGTH                       (= 6, nodes 2,3,4,5,6,7,8)
    a = distance from CYCLE START to MEETING POINT

Phase 1: Where do slow and fast meet?

  slow travels: F + a  steps
  fast travels: F + a + n*C  steps  (n extra loops around cycle)

  Since fast = 2 * slow:
    F + a + n*C = 2*(F + a)
    n*C = F + a
    F = n*C - a         ← KEY EQUATION

  Example: F=2, C=6, a=?
    If n=1: F = C - a → 2 = 6 - a → a = 4
    Meeting point = 4 steps from cycle start = node 6

Phase 2: Why does resetting slow find the cycle start?

  After Phase 1: fast is at meeting point (a steps from cycle start)
  Reset slow to HEAD.

  Now both move 1 step at a time:
    slow travels F steps from HEAD → reaches cycle start
    fast travels F = n*C - a steps from meeting point
              = n*C - a steps = n full loops - a steps from meeting point
              = (- a + nC) steps from meeting point
              = end up exactly at cycle start!

  Because: meeting point is 'a' steps AFTER cycle start
           going (n*C - a) steps from meeting point brings you back
           exactly to cycle start (n full loops, minus a steps).

So both slow (from head) and fast (from meeting point) arrive at
cycle start at the same time!
"""

print("--- Floyd's Proof Summary ---")
print()
print("Variables:")
print("  F = head → cycle start")
print("  a = cycle start → meeting point")
print("  C = cycle length")
print()
print("Phase 1 math:")
print("  fast = 2 × slow")
print("  F + a + n×C = 2(F + a)")
print("  F = n×C - a  ← key equation")
print()
print("Phase 2 intuition:")
print("  slow starts from head, travels F steps → cycle start")
print("  fast starts from meeting point, travels n×C - a steps → cycle start")
print("  Both arrive simultaneously!")
print()

# Verify with example
F = 2; C = 6; n = 1
a = n * C - F
print(f"Example: F={F}, C={C}, n={n}")
print(f"  a = n×C - F = {n}×{C} - {F} = {a}")
print(f"  Meeting point: {a} steps from cycle start")
print(f"  Phase 2: slow travels {F} from head = cycle start")
print(f"           fast travels {n*C - a} from meeting point = cycle start ✓")
