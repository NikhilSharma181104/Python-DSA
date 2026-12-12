# Array Searching Algorithms

## What is Searching?
Finding whether an element exists in an array and returning its position/index.

## Topics Covered

### 1. Linear Search
- **Concept**: Check each element one by one
- **Works on**: Sorted or unsorted arrays
- **Time**: O(n)
- **Space**: O(1)
- **Best for**: Small arrays, unsorted data

### 2. Binary Search
- **Concept**: Divide and conquer on sorted arrays
- **Works on**: Only sorted arrays
- **Time**: O(log n)
- **Space**: O(1) iterative, O(log n) recursive
- **Best for**: Large sorted arrays

### 3. Modified Binary Search
- Advanced binary search patterns
- Search in rotated sorted array
- Search in 2D matrix
- Find k closest elements
- **Time**: O(log n) typically
- **Space**: O(1)

### 4. Ternary Search
- **Concept**: Divide and conquer into 3 parts using 2 midpoints (`mid1`, `mid2`)
- **Works on**: Monotonic (sorted) arrays and unimodal arrays/functions
- **Time**: O(log3 n)
- **Space**: O(1) iterative, O(log n) recursive
- **Best for**: Finding peak (maximum) or valley (minimum) in unimodal arrays and continuous functions

## Comparison

| Algorithm | Time | Space | Requirement |
|-----------|------|-------|-------------|
| Linear Search | O(n) | O(1) | None |
| Binary Search | O(log n) | O(1) | Sorted array |
| Modified BS | O(log n) | O(1) | Varies |
| Ternary Search | O(log3 n) | O(1) | Sorted (monotonic) or unimodal |

## When to Use What?

### Use Linear Search when:
- Array is unsorted
- Array is small (n < 100)
- Need to search once
- Simplicity is priority

### Use Binary Search when:
- Array is sorted
- Array is large
- Multiple searches needed
- Performance is critical

### Use Modified Binary Search when:
- Special array properties (rotated, 2D)
- Search space is monotonic
- Need O(log n) solution

### Use Ternary Search when:
- Array is unimodal (increases then decreases, or vice versa) to find peak/valley
- Optimizing a continuous unimodal function (`f(x)`)
- Note: For standard sorted arrays, prefer Binary Search (fewer comparisons per step)

## Key Insights

**Linear Search**:
- Simple to implement
- No preprocessing needed
- Works on any array

**Binary Search**:
- Much faster for large arrays
- Requires sorted array
- Eliminates half elements each step

**Modified Binary Search**:
- Powerful for complex problems
- Common in interviews
- Requires understanding of BS variants

**Ternary Search**:
- Splits search space into 3 parts (`mid1`, `mid2`)
- Fewer steps (`log3 n < log2 n`), but 2 comparisons per step makes Binary Search faster in practice for sorted arrays
- Shines on unimodal arrays and continuous function optimization where Binary Search cannot be directly applied

## Common Patterns
```python
# Linear Search
for i in range(len(arr)):
    if arr[i] == target:
        return i

# Binary Search
left, right = 0, len(arr) - 1
while left <= right:
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        left = mid + 1
    else:
        right = mid - 1

# Ternary Search (Monotonic Increasing)
left, right = 0, len(arr) - 1
while left <= right:
    mid1 = left + (right - left) // 3
    mid2 = right - (right - left) // 3
    if arr[mid1] == target:
        return mid1
    if arr[mid2] == target:
        return mid2
    if target < arr[mid1]:
        right = mid1 - 1
    elif target > arr[mid2]:
        left = mid2 + 1
    else:
        left, right = mid1 + 1, mid2 - 1

# Ternary Search (Unimodal Peak)
left, right = 0, len(arr) - 1
while right - left > 2:
    mid1 = left + (right - left) // 3
    mid2 = right - (right - left) // 3
    if arr[mid1] < arr[mid2]:
        left = mid1 + 1
    else:
        right = mid2 - 1
return max(range(left, right + 1), key=lambda i: arr[i])
```

## Interview Tips
- Always ask: "Is the array sorted?"
- Binary search saves time but needs sorted data
- Practice modified BS patterns
- Understand when to use left < right vs left <= right
- Use Ternary Search for unimodal arrays/functions (peak/valley), and Binary Search for sorted arrays

## Next Steps
After searching, learn:
- Sorting algorithms
- Two Pointers pattern
- Binary Search patterns (advanced)
