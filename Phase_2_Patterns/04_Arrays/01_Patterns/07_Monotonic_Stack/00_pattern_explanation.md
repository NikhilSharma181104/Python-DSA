# Monotonic Stack

## What is it?

A stack that maintains elements in strictly increasing or decreasing order.
When a new element violates the order, pop until the order is restored.
Used to find the next/previous greater/smaller element in O(n).

## Two Variants

### Monotonic Decreasing Stack (Next Greater Element)

Stack top is always the largest. Pop when a greater element arrives.

```python
stack = []   # stores indices
result = [-1] * n

for i in range(n):
    while stack and arr[stack[-1]] < arr[i]:
        idx = stack.pop()
        result[idx] = arr[i]   # arr[i] is the next greater for idx
    stack.append(i)
```

### Monotonic Increasing Stack (Next Smaller Element)

Stack top is always the smallest. Pop when a smaller element arrives.

```python
stack = []
result = [-1] * n

for i in range(n):
    while stack and arr[stack[-1]] > arr[i]:
        idx = stack.pop()
        result[idx] = arr[i]
    stack.append(i)
```

## Time: O(n) | Space: O(n)

Each element is pushed and popped at most once → O(n) total.

## When to Use?

- "Next greater/smaller element"
- "Previous greater/smaller element"
- "Largest rectangle / area" problems
- "Stock span" type problems
- Any problem needing the nearest element satisfying a condition

## Problems

- `01_next_greater_element.py`
- `02_stock_span.py`
- `03_largest_rectangle_histogram.py`
