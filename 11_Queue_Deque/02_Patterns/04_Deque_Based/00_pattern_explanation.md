# Pattern 4: Deque Based

## What is it?

Deque (Double-Ended Queue) ko use karo jab dono taraf se
efficient insert/remove chahiye — especially sliding window problems.

Most common: **Monotonic Deque** — deque mein elements ek order mein rahe
(increasing ya decreasing), useful for window max/min in O(1).

```
Sliding Window Maximum  k=3  nums=[1,3,-1,-3,5,3,6,7]

  i=0: dq=[]   → push 0          → dq=[0]
  i=1: 3>1     → pop 0, push 1   → dq=[1]      (1 is bigger than 0)
  i=2: -1<3    → push 2          → dq=[1,2]
  window [0..2]: max = nums[dq[0]] = nums[1] = 3  ✅

  i=3: -3<-1   → push 3          → dq=[1,2,3]
  window [1..3]: max = nums[1] = 3  ✅

  i=4: 5>-3,-1,3 → pop 3,2,1, push 4 → dq=[4]
  window [2..4]: max = nums[4] = 5  ✅
```

---

## When to Use?

- "Sliding window maximum / minimum dhundo"
- "K elements ki window mein max/min — O(n) time"
- "Dono taraf se O(1) access chahiye"
- "Palindrome check using deque"
- "First unique in stream"

---

## Monotonic Deque Template (Sliding Window Max)

```python
from collections import deque

def sliding_window_max(nums, k):
    dq = deque()    # stores indices, decreasing by nums value
    result = []

    for i in range(len(nums)):
        # Remove indices out of current window
        while dq and dq[0] < i - k + 1:
            dq.popleft()

        # Remove smaller elements (maintain decreasing order)
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()

        dq.append(i)

        # Window complete — dq[0] is index of max
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result
```

---

## Stack vs Deque for Monotonic Problems

| Feature        | Monotonic Stack       | Monotonic Deque        |
| -------------- | --------------------- | ---------------------- |
| Access         | Top only              | Both front and rear    |
| Use case       | NGE/NSE, histogram    | Sliding window max/min |
| Window removal | ❌ Can't remove front | ✅ popleft() O(1)      |

**Rule:** Window mein out-of-range elements remove karne hain → Deque use karo.

---

## Time & Space

- Time: O(n) — har element max ek baar push, ek baar pop
- Space: O(k) — at most k elements in deque at any time

---

## Problems in This Folder

| File                           | Problem                          | Difficulty |
| ------------------------------ | -------------------------------- | ---------- |
| `01_sliding_window_maximum.py` | Sliding Window Maximum (LC 239)  | Hard       |
| `02_first_unique_in_stream.py` | First Unique Character in Stream | Medium     |
