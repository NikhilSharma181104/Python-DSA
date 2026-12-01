# Two Pointers Pattern - Comprehensive Guide ⭐⭐⭐

## What is the Two Pointers Pattern?

The **Two Pointers** technique uses two (or three) integer index variables that traverse a linear data structure (arrays, strings) in coordinated steps.

It is primarily used to:
1. **Reduce Time Complexity:** Transform quadratic $O(n^2)$ nested-loop pair searches into linear $O(n)$ traversals by exploiting monotonicity or greedy elimination.
2. **Optimize Space Complexity:** Modify arrays in-place in $O(1)$ auxiliary space instead of allocating $O(n)$ secondary buffer arrays.

---

## High-Level Classification

```
                          Two Pointers
                               │
       ┌───────────────────────┼────────────────────────┐
       ▼                       ▼                        ▼
01. Opposite Ends      02. Same Direction       03. Dutch National Flag
 (Converging)            (Fast & Slow)             (3-Way Partition)
 • Left & Right          • Reader & Writer        • Low, Mid, High
 • Move toward center    • Move in same direction • 3 zones + 1 unknown
 • O(n) search/pruning   • O(1) in-place filter   • Single-pass sorting
```

---

## 1. Opposite Ends (Converging Pointers)

### Core Concept
Pointers start at the extremes of the array and move toward each other:
```text
Index:    0     1     2     3    ...    n-2   n-1
         [L]   --->                     <---  [R]
```
At each step, we evaluate the state formed by `(arr[left], arr[right])`. Based on a mathematical guarantee (sorted order or a greedy constraint), we decide which pointer to advance inward.

### Why It Eliminates $O(n^2)$ Search Space
In an unsorted array, testing all pairs takes $O(n^2)$ combinations. However, if the array is **sorted** (or bounded monotonically):
- If `arr[left] + arr[right] < target`: Since `arr[right]` is already the largest available value in the active range, pairing `arr[left]` with *any* other element in the range will also yield a sum smaller than target. Thus, `arr[left]` can never be part of a valid solution $\rightarrow$ safely advance `left += 1` (prunes an entire row of candidates).
- If `arr[left] + arr[right] > target`: Similarly, `arr[right]` is too large even with the smallest element $\rightarrow$ safely advance `right -= 1` (prunes an entire column).

### Greedy Variant (Bottleneck Elimination)
When calculating metrics bounded by an extreme (such as area determined by width and the shorter boundary):
$$\text{Metric} = \min(h[\text{left}], h[\text{right}]) \times (\text{right} - \text{left})$$
- Moving either pointer inwards **strictly reduces width** by 1.
- If you move the pointer pointing to the **taller** boundary, the new height is still capped by the shorter boundary (or worse), so the metric can **only decrease**.
- The only potential for improvement lies in moving the **shorter** boundary inward in search of a taller line.
- **Rule:** Always advance the pointer holding the bottleneck value.

### Implementation Template
```python
def opposite_ends_template(arr, target):
    left = 0
    right = len(arr) - 1

    while left < right:
        current = evaluate(arr[left], arr[right])

        if current == target:
            # Handle match (or record pair)
            left += 1
            right -= 1
        elif current < target:
            left += 1   # Increase metric
        else:
            right -= 1  # Decrease metric

    return -1
```

### Multi-Pointer Extensions (3Sum, 4Sum)
To find combinations of 3 or more elements:
1. Sort the array.
2. Fix the first element using an outer loop `for i in range(len(arr) - 2):`.
3. Use two converging pointers on the remaining subarray `[i + 1 ... n - 1]`.
4. Reduces $O(n^3)$ to $O(n^2)$, or general $K$-Sum from $O(n^k)$ to $O(n^{k-1})$.

### When to Use
- Input array is **sorted** (or can be sorted in $O(n \log n)$).
- Problem asks for **pairs / triplets / quadruplets** meeting a sum or difference condition.
- Symmetric comparison (palindromes, reversing sequences).
- Bounded optimization where narrowing the span allows greedy elimination.

### Key Traps & Invariants
- **Termination condition:** `left < right` when looking for two distinct elements; `left <= right` when the center element itself can be evaluated.
- **Skipping duplicates:** When unique tuples are required, skip consecutive identical elements after processing a match:
  ```python
  while left < right and arr[left] == arr[left + 1]:
      left += 1
  while left < right and arr[right] == arr[right - 1]:
      right -= 1
  left += 1
  right -= 1
  ```

---

## 2. Same Direction (Fast & Slow / Reader-Writer)

### Core Concept
Both pointers start at the front and traverse forward, but they perform distinct roles:
```text
Index:    0     1     2    ...    slow    ...    fast    ...   n-1
        [---- Valid Prefix ----]   [W]            [R]
                                 (Writer)       (Reader)
```
- **Fast Pointer (Reader / Explorer):** Scans every element sequentially.
- **Slow Pointer (Writer / Boundary):** Tracks the boundary of the processed, retained subarray.

### Why It Eliminates Extra Space
Standard approaches build an auxiliary array ($O(n)$ space) to collect items passing a filter. 
The Fast & Slow technique operates **in-place** because:
- The reader (`fast`) is always ahead of or equal to the writer (`slow`).
- It reads data before that index is ever overwritten by `slow`.
- Requires $O(1)$ extra memory.

### Two Common Operational Variants

#### Variant A: Overwrite / Compaction (e.g., Deduplication)
Used when the valid elements just need to be collected in the prefix:
```python
slow = 0
for fast in range(1, len(arr)):
    if arr[fast] != arr[slow]:   # New unique item discovered
        slow += 1
        arr[slow] = arr[fast]
# arr[0 ... slow] contains the compacted valid result
```

#### Variant B: Swap / Relative Partitioning (e.g., Shifting specific values)
Used when you must maintain relative order of one group while shifting another to the end:
```python
slow = 0
for fast in range(len(arr)):
    if is_target(arr[fast]):
        arr[slow], arr[fast] = arr[fast], arr[slow]
        slow += 1
# Target elements are kept in front in their original relative order
```

### When to Use
- "In-place" array modification with $O(1)$ extra space constraint.
- Removing or filtering elements based on a condition.
- Partitioning elements while preserving their relative order.
- Finding cycles or midpoints (Tortoise and Hare technique in linked lists / sequences).

### Key Traps & Invariants
- **Writer boundary offset:** Be clear whether `slow` points to the *last written valid element* (return `slow + 1` for length) or the *next available empty slot* (return `slow`).
- **Data safety:** Ensure `fast >= slow` invariant always holds so that unvisited elements are never overwritten prematurely.

---

## 3. Partition / Dutch National Flag (Three-Way Partitioning)

### Core Concept
A three-pointer technique that partitions an array into three distinct contiguous categories in a single pass ($O(n)$ time and $O(1)$ auxiliary space).

The array is maintained under **4 explicit invariant regions**:
```text
[ 0 ... low - 1 ]   [ low ... mid - 1 ]   [ mid ... high ]   [ high + 1 ... n - 1 ]
   Region 1              Region 2            Unexplored             Region 3
  (e.g., 0 / < Pivot)   (e.g., 1 / == Pivot)   (Unknown)           (e.g., 2 / > Pivot)
```

- `low`: Next index where a Region 1 element should go.
- `mid`: Current element being inspected in the unexplored zone.
- `high`: Next index where a Region 3 element should go.

### State Transitions
We inspect `arr[mid]` while `mid <= high`:

```
               ┌── If arr[mid] == Region 1 ──> Swap(arr[low], arr[mid]), low++, mid++
               │
arr[mid] State ┼── If arr[mid] == Region 2 ──> mid++ (Already in correct place)
               │
               └── If arr[mid] == Region 3 ──> Swap(arr[mid], arr[high]), high--
                                               (mid does NOT advance!)
```

### Why Does `mid` NOT Advance on Region 3 Swap?
- When swapping with `low`: The value at `low` has already been passed by `mid`, meaning it is guaranteed to be a Region 2 value (or `low == mid`). Hence, both `low` and `mid` can safely advance.
- When swapping with `high`: The value at `high` was previously in the **unexplored zone**. We do not know what was swapped into `arr[mid]`. It must be evaluated on the next iteration.

### Implementation Template
```python
def dutch_flag_partition(arr, val_low, val_mid):
    low = 0
    mid = 0
    high = len(arr) - 1

    while mid <= high:
        if arr[mid] == val_low:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == val_mid:
            mid += 1
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1   # Do not increment mid here!
```

### When to Use
- Array consists of items belonging to **exactly 3 categories or keys** (e.g., `[0, 1, 2]`, negative/zero/positive, red/white/blue).
- Single-pass $O(n)$ requirement where counting sort (two-pass) is prohibited.
- 3-Way QuickSort partitioning (fat-pivot partition to handle duplicate keys).

### Key Traps & Invariants
- **Loop boundary:** Must be `while mid <= high` (not `<`). `high` points to an unexplored element; terminating at `mid < high` leaves the element at `high` unclassified.
- **Accidentally advancing `mid` on `high` swap:** Leads to unsorted arrays because newly swapped-in elements bypass evaluation.

---

## Pattern Comparison Matrix

| Property | 01. Opposite Ends | 02. Same Direction | 03. Dutch National Flag |
| :--- | :--- | :--- | :--- |
| **Number of Pointers** | 2 (`left`, `right`) | 2 (`slow`, `fast`) | 3 (`low`, `mid`, `high`) |
| **Starting Points** | Opposite extremes (`0`, `n - 1`) | Front (`0`, `0` or `1`) | Front & Back (`0`, `0`, `n - 1`) |
| **Movement Direction** | Inward (converging) | Forward (same direction) | `mid` & `low` forward, `high` backward |
| **Primary Goal** | Search space elimination ($O(n^2) \rightarrow O(n)$) | In-place filtering / compaction ($O(n)$ space $\rightarrow O(1)$) | Single-pass 3-way grouping / sorting ($O(n)$ time, $O(1)$ space) |
| **Key Invariant** | Monotonicity or bounding property | Prefix up to `slow` holds validated result | 3 sorted regions + 1 shrinking unknown zone |
| **Typical Condition** | Input is sorted or symmetric | Relative order preservation / in-place | 3 distinct keys or pivot-based partition |
| **Time Complexity** | $O(n)$ (or $O(n^{k-1})$ for k-sum) | $O(n)$ | $O(n)$ single pass |
| **Space Complexity** | $O(1)$ auxiliary | $O(1)$ auxiliary | $O(1)$ auxiliary |

---

## Mental Checklist Before Writing Code

1. **Are the elements sorted?**
   - Yes $\rightarrow$ Consider **Opposite Ends** if looking for pairs, bounds, or extremes.
   - No $\rightarrow$ Can you sort without breaking requirements? If not, Opposite Ends won't work for sum targets.
2. **Is it an in-place modification?**
   - Removing duplicates, moving elements $\rightarrow$ **Same Direction (Reader-Writer)**.
3. **Are there 3 distinct categories / a pivot partition?**
   - Three groups in a single pass $\rightarrow$ **Dutch National Flag (Three-Way Partition)**.
4. **Did you verify loop termination and pointer progression?**
   - Opposite Ends: `<` vs `<=`
   - Reader-Writer: Are unread elements safe from overwrite?
   - Dutch Flag: Did you freeze `mid` after swapping with `high`?

