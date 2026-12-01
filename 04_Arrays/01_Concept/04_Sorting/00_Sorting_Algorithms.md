# Array Sorting Algorithms

## What is Sorting?

Arranging array elements in a specific order (ascending or descending).

## Topics Covered

### Comparison-Based Sorts

#### 1. Bubble Sort

- **Time**: O(n²) worst/average, O(n) best
- **Space**: O(1)
- **Stable**: Yes
- **Best for**: Small arrays, educational purposes
- **Advantages**: Simple to understand and implement, stable, in-place, adaptive with optimization
- **Disadvantages**: Very slow for large arrays (O(n²)), performs many unnecessary swaps

#### 2. Selection Sort

- **Time**: O(n²) all cases
- **Space**: O(1)
- **Stable**: No
- **Best for**: Small arrays, minimal swaps needed
- **Advantages**: Simple implementation, in-place, performs few swaps (good when memory writes are expensive)
- **Disadvantages**: Always O(n²) time complexity, unstable, not adaptive

#### 3. Insertion Sort

- **Time**: O(n²) worst/average, O(n) best
- **Space**: O(1)
- **Stable**: Yes
- **Best for**: Nearly sorted arrays, small arrays
- **Advantages**: Simple, stable, in-place, adaptive (excellent for nearly sorted data), online sorting capability
- **Disadvantages**: O(n²) worst case, slow for large or reverse-sorted arrays

#### 4. Merge Sort

- **Time**: O(n log n) all cases
- **Space**: O(n)
- **Stable**: Yes
- **Best for**: Large arrays, guaranteed O(n log n)
- **Advantages**: Guaranteed O(n log n) performance, stable, works well for large datasets, good for external sorting
- **Disadvantages**: Requires O(n) extra space, not in-place, slower than quicksort for small arrays

#### 5. Quick Sort

- **Time**: O(n log n) average, O(n²) worst
- **Space**: O(log n)
- **Stable**: No
- **Best for**: General purpose, average case
- **Advantages**: Fast average case performance, in-place, cache-friendly, widely used in practice
- **Disadvantages**: O(n²) worst case, unstable, poor performance on nearly sorted data

#### 6. Shell Sort

- **Time**: O(n log² n) / O(n^(3/2)) average, O(n²) worst (Shell's gap), O(n) best
- **Space**: O(1)
- **Stable**: No
- **Best for**: Medium-sized arrays, embedded systems with limited stack space
- **Advantages**: In-place, adaptive, significant improvement over standard Insertion Sort (O(n²)), no recursion stack overhead
- **Disadvantages**: Unstable, performance heavily dependent on gap sequence, slower than O(n log n) algorithms on large datasets

### Non-Comparison Sorts

#### 7. Counting Sort

- **Time**: O(n + k) where k = range
- **Space**: O(k)
- **Stable**: Yes
- **Best for**: Small range of integers
- **Advantages**: Linear time complexity for small ranges, stable, very fast when range is known
- **Disadvantages**: Requires known integer range, O(k) space where k can be large, not suitable for non-integers

#### 8. Radix Sort

- **Time**: O(d × (n + k)) where d = digits
- **Space**: O(n + k)
- **Stable**: Yes
- **Best for**: Fixed-length integers
- **Advantages**: Linear time for fixed number of digits, stable, efficient for large datasets
- **Disadvantages**: Requires fixed-length keys, more complex implementation, space overhead

#### 9. Bucket Sort

- **Time**: O(n + k) average, O(n²) worst
- **Space**: O(n + k)
- **Stable**: Yes
- **Best for**: Uniformly distributed data
- **Advantages**: Linear average case, stable, good for uniformly distributed floating-point numbers
- **Disadvantages**: O(n²) worst case, performance depends on data distribution, space overhead

## Comparison Table

| Algorithm | Time (Avg) | Time (Worst) | Space    | Stable | In-place |
| --------- | ---------- | ------------ | -------- | ------ | -------- |
| Bubble    | O(n²)      | O(n²)        | O(1)     | ✅     | ✅       |
| Selection | O(n²)      | O(n²)        | O(1)     | ❌     | ✅       |
| Insertion | O(n²)      | O(n²)        | O(1)     | ✅     | ✅       |
| Merge     | O(n log n) | O(n log n)   | O(n)     | ✅     | ❌       |
| Quick     | O(n log n) | O(n²)        | O(log n) | ❌     | ✅       |
| Shell     | O(n^1.3)   | O(n²)        | O(1)     | ❌     | ✅       |
| Counting  | O(n + k)   | O(n + k)     | O(k)     | ✅     | ❌       |
| Radix     | O(d×n)     | O(d×n)       | O(n)     | ✅     | ❌       |
| Bucket    | O(n + k)   | O(n²)        | O(n)     | ✅     | ❌       |

## When to Use What?

### Small Arrays (n < 50)

- **Insertion Sort**: Simple, efficient for small n

### Medium Arrays / Stack-Constrained Systems (n < 1000)

- **Shell Sort**: In-place, O(1) space, no recursion stack, much faster than Insertion Sort

### General Purpose

- **Quick Sort**: Fast average case
- **Merge Sort**: Guaranteed O(n log n), stable

### Nearly Sorted

- **Insertion Sort**: O(n) for nearly sorted

### Space Constrained

- **Shell Sort**: O(1) extra space, in-place
- **Quick Sort**: O(log n) stack space

### Need Stability

- **Merge Sort**: Stable, O(n log n)
- **Insertion Sort**: Stable, good for small n

### Integer Arrays (Small Range)

- **Counting Sort**: O(n + k), very fast
- **Radix Sort**: O(d × n), for fixed digits

## Key Concepts

### Stability

Stable sort maintains relative order of equal elements.
Example: [(1,a), (1,b)] → [(1,a), (1,b)] (order preserved)

### In-place

In-place sort uses O(1) extra space (modifies original array).

### Adaptive

Adaptive sort performs better on partially sorted data.

## Interview Tips

- **Default choice**: Quick Sort or Merge Sort
- **Ask about**: Array size, data distribution, stability requirement
- **Know trade-offs**: Time vs Space, Stable vs Unstable
- **Python's sort()**: Uses Timsort (hybrid of Merge + Insertion)

## Common Patterns

```python
# Simple sorts (O(n²))
for i in range(n):
    for j in range(n-i-1):
        if arr[j] > arr[j+1]:
            swap(arr[j], arr[j+1])

# Divide and Conquer (O(n log n))
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)
```

## Next Steps

After sorting, learn:

- Array patterns (Two Pointers, Sliding Window)
- Binary Search (works on sorted arrays)
- Advanced problems using sorted arrays
