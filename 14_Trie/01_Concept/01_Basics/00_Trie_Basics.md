# Trie Basics

## Files in This Section

| File                    | Topic                                           |
| ----------------------- | ----------------------------------------------- |
| `01_what_is_trie.py`    | TrieNode class, insert, search, startsWith      |
| `02_trie_operations.py` | Delete, count words, count prefix, autocomplete |

---

## 1. What is a Trie?

A **Trie** (prefix tree) is a tree where each path from root to a
marked node spells out a word. All words sharing a prefix share the
same path from the root.

```
Words: ["app", "apple", "api", "bat"]

           root
          /    \
         a      b
         |      |
         p      a
        / \      \
       p   i      t*
       |   |
       *   *
       |
       l
       |
       e*

* = end of word marker
```

- "app" and "apple" share the path: root→a→p→p
- "api" shares root→a→p with "app"/"apple"

---

## 2. TrieNode Structure

```python
class TrieNode:
    def __init__(self):
        self.children = {}     # char → TrieNode
        self.is_end   = False  # marks end of a complete word
```

- `children`: dictionary mapping each character to the next node
- `is_end`: True means a complete word ends at this node

---

## 3. Core Operations & Complexity

| Operation       | Time    | Space   | Notes                       |
| --------------- | ------- | ------- | --------------------------- |
| Insert          | O(L)    | O(L)    | L = word length             |
| Search          | O(L)    | O(1)    | Exact word match            |
| startsWith      | O(L)    | O(1)    | Prefix match                |
| Delete          | O(L)    | O(1)    | Must handle shared prefixes |
| Build (n words) | O(n\*L) | O(n\*L) | Total nodes ≤ n \* L        |

---

## 4. Trie vs HashMap

| Aspect           | Trie                          | HashMap                 |
| ---------------- | ----------------------------- | ----------------------- |
| Prefix search    | O(L) — natural                | O(n\*L) — scan all keys |
| Exact search     | O(L)                          | O(L) average            |
| Space            | O(n\*L) worst                 | O(n\*L)                 |
| Autocomplete     | Efficient subtree traversal   | Requires full scan      |
| Sorted iteration | DFS gives lexicographic order | Need to sort keys       |

Use a Trie when prefix operations matter.

---

## 5. Two Variants

| Variant        | Keys            | Use Case                           |
| -------------- | --------------- | ---------------------------------- |
| Character Trie | Strings         | Autocomplete, spell check, search  |
| Bitwise Trie   | Integers (bits) | Max XOR, min XOR, bit manipulation |
