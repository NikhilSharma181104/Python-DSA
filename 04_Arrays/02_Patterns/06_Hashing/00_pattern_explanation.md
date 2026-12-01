# Hashing Pattern ⭐⭐⭐

## What is Hashing?

Hashing = O(1) lookup using HashMap/HashSet

- Fast search, insert, delete
- Trade space for time

## Data Structures

### HashMap (Dictionary)

```python
hash_map = {}
hash_map[key] = value  # O(1)
value = hash_map[key]  # O(1)
```

### HashSet (Set)

```python
hash_set = set()
hash_set.add(element)  # O(1)
if element in hash_set:  # O(1)
```

## When to Use?

✅ Need fast lookup (O(1))
✅ Count frequency
✅ Find complement/pair
✅ Track seen elements
✅ Group by key

## Pattern Recognition

Keywords:

- "Find pair"
- "Count frequency"
- "Check if exists"
- "Group by..."
- "Unique elements"

## Common Patterns

### 1. Complement Lookup

```python
# Two Sum
seen = {}
for i, num in enumerate(arr):
    if target - num in seen:
        return [seen[target - num], i]
    seen[num] = i
```

### 2. Frequency Counter

```python
freq = {}
for num in arr:
    freq[num] = freq.get(num, 0) + 1
```

### 3. Seen Before

```python
seen = set()
for num in arr:
    if num in seen:
        return True  # Duplicate
    seen.add(num)
```

## Time Complexity

- Insert: O(1) average
- Search: O(1) average
- Delete: O(1) average
- Worst case: O(n) (rare, hash collision)

## Space Complexity

O(n) - Store n elements

## Common Problems

1. Two Sum (unsorted)
2. Group Anagrams
3. Longest Consecutive Sequence
4. Find Duplicates
5. Subarray Sum = K

## Comparison

| Operation | Array | HashMap |
| --------- | ----- | ------- |
| Search    | O(n)  | O(1)    |
| Insert    | O(1)  | O(1)    |
| Delete    | O(n)  | O(1)    |
| Ordered   | Yes   | No      |

## Files in This Folder

- `01_two_sum.py` - Two sum with hashing
- `02_group_anagrams.py` - Group anagram strings
- `03_longest_consecutive_sequence.py` - Longest consecutive sequence
- `04_find_all_duplicates_in_an_array.py` - Find all duplicates

## Key Takeaways

✅ Hashing = O(1) lookup
✅ Trade space for time
✅ HashMap for key-value pairs
✅ HashSet for unique elements
✅ Very common in interviews!
