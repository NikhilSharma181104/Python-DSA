# Pattern 1: 1D DP

## What is it?

Problems where the DP state is a **single index** — dp[i] represents
the answer for the first i elements (or up to position i).

```
dp[0]  dp[1]  dp[2]  dp[3]  ...  dp[n]
  ↑      ↑      ↑      ↑           ↑
base   built  built  built       answer
       from   from   from
       dp[0]  dp[1]  dp[2]
              dp[0]  dp[1]
                     dp[0]
```

---

## Two Sub-Patterns

### Linear DP
dp[i] depends on a fixed number of previous states.
- Climbing Stairs: dp[i] = dp[i-1] + dp[i-2]
- House Robber:    dp[i] = max(dp[i-1], dp[i-2] + nums[i])
- Coin Change:     dp[i] = min(dp[i-c] + 1) for each coin c

### Kadane's Algorithm (Maximum Subarray)
dp[i] = max subarray sum ending at index i.
- dp[i] = max(nums[i], dp[i-1] + nums[i])
- "Extend previous subarray OR start fresh at nums[i]"

---

## Templates

### Linear DP
```python
dp = [0] * (n + 1)
dp[0] = base_case
for i in range(1, n + 1):
    dp[i] = f(dp[i-1], dp[i-2], ...)
return dp[n]
```

### Space-Optimised (when dp[i] only needs dp[i-1], dp[i-2])
```python
prev2, prev1 = base0, base1
for i in range(2, n + 1):
    curr  = f(prev1, prev2)
    prev2, prev1 = prev1, curr
return prev1
```

### Kadane's
```python
max_ending_here = max_so_far = nums[0]
for num in nums[1:]:
    max_ending_here = max(num, max_ending_here + num)
    max_so_far      = max(max_so_far, max_ending_here)
return max_so_far
```

---

## Time & Space

| Problem          | Time  | Space (full) | Space (opt) |
| ---------------- | ----- | ------------ | ----------- |
| Climbing Stairs  | O(n)  | O(n)         | O(1)        |
| House Robber     | O(n)  | O(n)         | O(1)        |
| Coin Change      | O(n*k)| O(n)         | O(n)        |
| Max Subarray     | O(n)  | O(n)         | O(1)        |

---

## Files in This Section

| File                    | Problems                                          |
| ----------------------- | ------------------------------------------------- |
| `01_linear_dp.py`       | Climbing Stairs (LC 70), House Robber (LC 198), Decode Ways (LC 91) |
| `02_kadane.py`          | Max Subarray (LC 53), Max Product Subarray (LC 152) |
