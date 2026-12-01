# Pattern 1: Prefix-Based Trie

## What is it?

A character trie where the primary operations are:

1. **Insert / Search** — store words and do exact lookups
2. **Prefix Match** — find all words starting with a given prefix

This is the foundational trie pattern — every other trie problem
builds on these two operations.

---

## Insert / Search

```
Insert "apple":
root → a → p → p → l → e*

Search "apple": walk root→a→p→p→l→e, check is_end → True
Search "app":   walk root→a→p→p, check is_end → False (no marker)
startsWith "app": walk root→a→p→p, node exists → True
```

### Template

```python
def insert(word):
    node = root
    for ch in word:
        if ch not in node.children:
            node.children[ch] = TrieNode()
        node = node.children[ch]
    node.is_end = True

def search(word):
    node = root
    for ch in word:
        if ch not in node.children: return False
        node = node.children[ch]
    return node.is_end
```

---

## Prefix Match

```
Words: ["apple","app","application","bat"]
startsWith("app") → True   (3 words share this prefix)
autocomplete("app") → ["app","apple","application"]

Walk to the prefix node, then DFS/BFS the subtree to collect
all words (paths to is_end nodes).
```

### Template

```python
def autocomplete(prefix):
    node = root
    for ch in prefix:
        if ch not in node.children: return []
        node = node.children[ch]
    # DFS from here to collect all words
    results = []
    collect(node, prefix, results)
    return results
```

---

## Time & Space

| Operation    | Time   | Space |
| ------------ | ------ | ----- |
| Insert       | O(L)   | O(L)  |
| Search       | O(L)   | O(1)  |
| startsWith   | O(L)   | O(1)  |
| Autocomplete | O(L+W) | O(W)  |

L = word/prefix length, W = number of matching words

---

## Files in This Section

| File                              | Problem                             |
| --------------------------------- | ----------------------------------- |
| `01_implement_trie.py`            | Implement Trie (LC 208)             |
| `02_search_suggestions_system.py` | Search Suggestions System (LC 1268) |
| `03_replace_words.py`             | Replace Words (LC 648)              |
