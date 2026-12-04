# Trie Algorithms Overview

Core algorithmic techniques built on the trie structure.

---

## Files in This Section

| File                       | Algorithm              | Key Idea                                        |
| -------------------------- | ---------------------- | ----------------------------------------------- |
| `01_trie_with_wildcard.py` | Wildcard Search        | '.' matches any char — DFS through all branches |
| `02_word_break.py`         | Word Break (DP + Trie) | Check if string can be segmented using a dict   |

---

## Summary

| Algorithm       | Time         | Space   | Notes                         |
| --------------- | ------------ | ------- | ----------------------------- |
| Wildcard Search | O(L \* 26^k) | O(L)    | k = number of wildcards       |
| Word Break      | O(n²)        | O(n\*L) | DP memoisation on top of trie |
