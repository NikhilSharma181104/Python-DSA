# Strings — Algorithms

## What's Here?

String-specific named algorithms — pattern matching aur string processing
ke liye designed. Arrays ke searching algorithms se alag hain.

---

## Files in This Section

| File                  | Algorithm                               | Time        | Space  |
| --------------------- | --------------------------------------- | ----------- | ------ |
| [`Phase_2_Patterns/06_Strings/01_Algorithms/01_kmp_algorithm.py`](../../../Phase_2_Patterns/06_Strings/01_Algorithms/01_kmp_algorithm.py) | KMP — pattern matching with LPS table   | O(n+m)      | O(m)   |
| [`Phase_2_Patterns/06_Strings/01_Algorithms/02_rabin_karp.py`](../../../Phase_2_Patterns/06_Strings/01_Algorithms/02_rabin_karp.py)    | Rabin-Karp — rolling hash pattern match | O(n+m) avg  | O(1)   |
| [`Phase_2_Patterns/06_Strings/01_Algorithms/03_z_algorithm.py`](../../../Phase_2_Patterns/06_Strings/01_Algorithms/03_z_algorithm.py)   | Z-Algorithm — Z-array for pattern match | O(n+m)      | O(n+m) |
| [`Phase_2_Patterns/06_Strings/01_Algorithms/04_boyer_moore.py`](../../../Phase_2_Patterns/06_Strings/01_Algorithms/04_boyer_moore.py)   | Boyer-Moore — right-to-left matching    | O(n/m) best | O(m)   |

---

## Algorithm Comparison

| Algorithm   | Time (best) | Time (worst) | Key Idea                          |
| ----------- | ----------- | ------------ | --------------------------------- |
| Naive       | O(n)        | O(n×m)       | Check every position              |
| KMP         | O(n+m)      | O(n+m)       | LPS table — skip on mismatch      |
| Rabin-Karp  | O(n+m)      | O(n×m)       | Rolling hash — O(1) compare       |
| Z-Algorithm | O(n+m)      | O(n+m)       | Z-array — how much matches prefix |
| Boyer-Moore | O(n/m)      | O(n×m)       | Bad char + good suffix rules      |

> Note: KMP aur Rabin-Karp `03_Searching/` mein bhi hain —
> wahan ke files overview ke liye hain, yahan deep implementation hai.
