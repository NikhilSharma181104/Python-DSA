# Array Traversal

## What is Traversal?
Traversal means visiting each element of an array to perform some operation (read, print, process, etc.)

## Topics Covered

### 1. Linear Traversal (Forward)
- Start to end traversal
- Using for loop with elements
- Using for loop with indices
- Using while loop
- **Time**: O(n), **Space**: O(1)

### 2. Reverse Traversal (Backward)
- End to start traversal
- Using negative indexing
- Using reversed() function
- Using range() in reverse
- **Time**: O(n), **Space**: O(1)

### 3. Circular Traversal
- Wrap around using modulo operator
- Useful for circular buffers
- Ring buffer implementation
- **Time**: O(k) for k elements, **Space**: O(1)

## Common Use Cases
- **Linear**: Sum, average, min, max, counting
- **Reverse**: Reverse operations, palindrome check
- **Circular**: Round-robin scheduling, circular queues

## Key Patterns
```python
# Forward
for element in arr:
    process(element)

# With index
for i in range(len(arr)):
    process(arr[i], i)

# Backward
for i in range(len(arr)-1, -1, -1):
    process(arr[i])

# Circular
for i in range(k):
    index = (start + i) % len(arr)
    process(arr[index])
```

## Time Complexity
All traversal methods: **O(n)** where n = array length

## Space Complexity
All methods: **O(1)** - No extra space needed

## When to Use?
- Need to visit all elements
- Perform operations on each element
- Calculate aggregate values (sum, count, etc.)
- Validation checks

## Next Steps
After traversal, learn:
- Searching algorithms
- Sorting algorithms
- Array patterns (Two Pointers, Sliding Window)
