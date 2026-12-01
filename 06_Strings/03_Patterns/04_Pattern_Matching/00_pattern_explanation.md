# Pattern Matching on Strings

## What is Pattern Matching?

Ek bade text mein ek chota pattern dhundna.

```
Text:    "a b c a b c a b d"
Pattern: "a b c a b d"
Found at: index 3
```

---

## Three Algorithms

### 1. KMP (Knuth-Morris-Pratt) — Failure Function

- **Idea:** Mismatch hone pe prefix table (LPS) use karke skip karo
- **Time:** O(n + m)
- **Space:** O(m) — LPS array ke liye
- **Best for:** Single pattern search, repeated patterns

### 2. Rabin-Karp — Rolling Hash

- **Idea:** Pattern ka hash nikalo, text ke har window ka hash compare karo
- **Time:** O(n + m) average, O(n\*m) worst case
- **Space:** O(1)
- **Best for:** Multiple pattern search, plagiarism detection

### 3. Z-Algorithm

- **Idea:** Z-array banao — har position pe longest substring jo prefix se match kare
- **Time:** O(n + m)
- **Space:** O(n + m)
- **Best for:** Pattern matching, string periodicity

---

## Comparison

| Algorithm   | Time (avg) | Space | Best Use Case              |
| ----------- | ---------- | ----- | -------------------------- |
| Naive       | O(n\*m)    | O(1)  | Small inputs, simple code  |
| KMP         | O(n+m)     | O(m)  | Single pattern, interviews |
| Rabin-Karp  | O(n+m)     | O(1)  | Multiple patterns          |
| Z-Algorithm | O(n+m)     | O(n)  | Prefix-based problems      |

---

## Files in This Folder

| File                  | Algorithm                 | Difficulty |
| --------------------- | ------------------------- | ---------- |
| `01_kmp_algorithm.py` | KMP (failure function)    | Medium     |
| `02_rabin_karp.py`    | Rabin-Karp (rolling hash) | Medium     |
| `03_z_algorithm.py`   | Z-Algorithm               | Medium     |
