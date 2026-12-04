# Pattern 4: Jump Game Pattern

## What is it?

Problems where you traverse an array by jumping, and greedily track the
**furthest reachable index** at each step. The key invariant:

> At every position `i`, we maintain `furthest` = the maximum index
> reachable from any position ≤ `i` seen so far.

If `i > furthest` at any point, position `i` is unreachable — return False.

---

## Sub-Problems

### Jump Game I (LC 55) — Can You Reach the End?

```
nums = [2, 3, 1, 1, 4]

i=0: furthest=max(0, 0+2)=2
i=1: furthest=max(2, 1+3)=4
i=2: furthest=max(4, 2+1)=4
i=3: furthest=max(4, 3+1)=4   ≥ 4 (last index) → True

nums = [3, 2, 1, 0, 4]

i=0: furthest=3
i=1: furthest=3
i=2: furthest=3
i=3: furthest=3
i=4: 4 > 3 → UNREACHABLE → False
```

### Jump Game II (LC 45) — Minimum Jumps to Reach End

Greedy BFS layer-by-layer:

```
nums = [2, 3, 1, 1, 4]   (n=5, target index=4)

jumps=0, current_end=0, furthest=0

i=0: furthest=max(0,0+2)=2; i==current_end → jumps=1, current_end=2
i=1: furthest=max(2,1+3)=4
i=2: furthest=max(4,2+1)=4; i==current_end → jumps=2, current_end=4 ≥ 4 → stop
Answer: 2
```

### Jump Game VII / Gas Station — Circular Reachability

The **Gas Station** (LC 134) problem is a circular variant: find a starting
position from which you can complete the circuit without running out of gas.

---

## Why Greedy Works

**Exchange argument for Jump Game II:**

- Any optimal solution that doesn't take the maximum-reach jump from a
  position can be improved by switching to the max-reach jump.
- Switching never increases the jump count and may reduce it.

---

## Template

```python
# Jump Game I — can you reach the end?
def can_jump(nums):
    furthest = 0
    for i in range(len(nums)):
        if i > furthest: return False      # unreachable
        furthest = max(furthest, i + nums[i])
    return True

# Jump Game II — minimum jumps
def jump(nums):
    jumps = 0; current_end = 0; furthest = 0
    for i in range(len(nums) - 1):        # don't jump from last
        furthest = max(furthest, i + nums[i])
        if i == current_end:              # must jump here
            jumps += 1
            current_end = furthest
            if current_end >= len(nums) - 1: break
    return jumps
```

---

## Time & Space

| Problem      | Time | Space |
| ------------ | ---- | ----- |
| Jump Game I  | O(n) | O(1)  |
| Jump Game II | O(n) | O(1)  |
| Gas Station  | O(n) | O(1)  |

---

## Related LeetCode Problems

| #    | Problem       | Difficulty |
| ---- | ------------- | ---------- |
| 55   | Jump Game     | Medium     |
| 45   | Jump Game II  | Medium     |
| 134  | Gas Station   | Medium     |
| 1306 | Jump Game III | Medium     |
| 1345 | Jump Game IV  | Hard       |

---

## Files in This Section

| File              | Content                                                 |
| ----------------- | ------------------------------------------------------- |
| `01_jump_game.py` | LC 55, LC 45, LC 134 Gas Station, LC 1306 Jump Game III |
