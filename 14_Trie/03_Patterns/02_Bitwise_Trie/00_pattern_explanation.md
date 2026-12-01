# Pattern 2: Bitwise Trie

## What is it?

A trie where each node has at most **2 children: 0 and 1**.
Integers are stored **bit by bit** from the most significant bit (MSB)
down to bit 0 (usually 31 bits for 32-bit integers).

```
Integer 6  = binary 110
Integer 3  = binary 011
Integer 5  = binary 101

Trie (3-bit for simplicity):
         root
        /    \
       0      1
       |     / \
       1    0   1
       |    |   |
       1    1   0
      (3)  (5) (6)
```

---

## Why Use It?

The bitwise trie lets you find the number that gives the
**maximum XOR** with a query number in **O(32) = O(1)** time,
versus O(n) brute force.

XOR maximisation strategy:

- At each bit level, try to go to the **opposite bit** of the query
- Opposite bit means XOR = 1 at that position (contributes to a larger XOR)
- If opposite branch doesn't exist, take the same branch (XOR = 0)

```
Query = 3 = 011
Trie has [6=110, 5=101, 3=011]

Bit 2: query bit = 0, try branch 1 → exists (6,5) → go right, XOR bit = 1
Bit 1: query bit = 1, try branch 0 → exists (5) → go right, XOR bit = 1
Bit 0: query bit = 1, try branch 0 → exists (5=101) → XOR bit = 1
Max XOR = 3 XOR 5 = 011 XOR 101 = 110 = 6
```

---

## Template

```python
class BitTrieNode:
    def __init__(self):
        self.children = [None, None]  # children[0], children[1]

class BitTrie:
    def __init__(self, bits=31):
        self.root = BitTrieNode()
        self.bits = bits

    def insert(self, num):
        node = self.root
        for i in range(self.bits, -1, -1):   # MSB to LSB
            bit = (num >> i) & 1
            if not node.children[bit]:
                node.children[bit] = BitTrieNode()
            node = node.children[bit]

    def max_xor(self, num):
        node = self.root
        xor  = 0
        for i in range(self.bits, -1, -1):
            bit      = (num >> i) & 1
            opposite = 1 - bit
            if node.children[opposite]:
                xor |= (1 << i)
                node = node.children[opposite]
            else:
                node = node.children[bit]
        return xor
```

---

## Time & Space

| Operation       | Time   | Space  |
| --------------- | ------ | ------ |
| Insert          | O(32)  | O(32)  |
| Max XOR         | O(32)  | O(1)   |
| Build n numbers | O(32n) | O(32n) |

All operations are effectively O(1) since 32 bits is a constant.

---

## Files in This Section

| File                         | Problem                                          |
| ---------------------------- | ------------------------------------------------ |
| `01_max_xor_two_numbers.py`  | Maximum XOR of Two Numbers in Array (LC 421)     |
| `02_max_xor_with_element.py` | Maximum XOR With an Element From Array (LC 1707) |
