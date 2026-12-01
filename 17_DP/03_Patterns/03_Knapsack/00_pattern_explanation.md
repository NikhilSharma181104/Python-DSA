# Pattern 3: Knapsack

## What is it?

A family of problems where you **choose items** subject to a constraint
(capacity, sum, count) to optimise a value.

Three variants:

---

## 0/1 Knapsack
Each item can be **taken once or not at all**.

```
items = [(weight=1, value=1), (weight=3, value=4), (weight=4, value=5)]
capacity = 4

dp[i][w] = max value using first i items with capacity w

     w=0  w=1  w=2  w=3  w=4
i=0   0    0    0    0    0
i=1   0    1    1    1    1    ← item1(w=1,v=1): take or skip
i=2   0    1    1    4    5    ← item2(w=3,v=4): take or skip
i=3   0    1    1    4    5    ← item3(w=4,v=5): 5 or 5 → 5

Answer: dp[3][4] = 5
```

Recurrence:
- Skip: dp[i][w] = dp[i-1][w]
- Take: dp[i][w] = dp[i-1][w - weight[i]] + value[i]   (if w >= weight[i])
- dp[i][w] = max(skip, take)

---

## Unbounded Knapsack
Each item can be **taken unlimited times**.

```
coins = [1, 5, 6, 9], amount = 11
dp[a] = min coins to make amount a

Key difference: when taking item i, stay at row i (not i-1)
→ In 1D dp, loop coins in outer and amounts in inner (forward)
```

---

## Subset Sum / Partition
Boolean variant — can we reach exactly a target sum?

```
nums = [1, 5, 11, 5], target = 11
dp[s] = True if subset sums to s

After each num, update dp backwards:
  dp[s] = dp[s] OR dp[s - num]
```

---

## Templates

### 0/1 Knapsack (1D space-optimised)
```python
dp = [0] * (capacity + 1)
for weight, value in items:
    for w in range(capacity, weight - 1, -1):  # BACKWARDS — avoid reuse
        dp[w] = max(dp[w], dp[w - weight] + value)
```

### Unbounded Knapsack
```python
dp = [0] * (capacity + 1)
for w in range(1, capacity + 1):
    for weight, value in items:
        if w >= weight:
            dp[w] = max(dp[w], dp[w - weight] + value)  # FORWARDS — allow reuse
```

### Subset Sum
```python
dp = [False] * (target + 1)
dp[0] = True
for num in nums:
    for s in range(target, num - 1, -1):  # BACKWARDS
        dp[s] = dp[s] or dp[s - num]
```

---

## Key Difference: Backwards vs Forwards

| Variant     | Inner loop direction | Why                              |
| ----------- | -------------------- | -------------------------------- |
| 0/1         | Backwards (↓)        | Each item used at most once      |
| Unbounded   | Forwards (↑)         | Same item can be reused          |

---

## Files in This Section

| File                   | Problems                                                   |
| ---------------------- | ---------------------------------------------------------- |
| `01_01_knapsack.py`    | 0/1 Knapsack, Partition Equal Subset Sum (LC 416)          |
| `02_unbounded.py`      | Coin Change (LC 322), Coin Change II (LC 518), Rod Cutting |
| `03_subset_sum.py`     | Subset Sum, Target Sum (LC 494), Last Stone Weight II (LC 1049) |
