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

## Comparison

| Algorithm | Time | Space | Requirement |
|-----------|------|-------|-------------|
| Linear Search | O(n) | O(1) | None |
| Binary Search | O(log n) | O(1) | Sorted array |
| Modified BS | O(log n) | O(1) | Varies |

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
```

## Interview Tips
- Always ask: "Is the array sorted?"
- Binary search saves time but needs sorted data
- Practice modified BS patterns
- Understand when to use left < right vs left <= right

## Next Steps
After searching, learn:
- Sorting algorithms
- Two Pointers pattern
- Binary Search patterns (advanced)
