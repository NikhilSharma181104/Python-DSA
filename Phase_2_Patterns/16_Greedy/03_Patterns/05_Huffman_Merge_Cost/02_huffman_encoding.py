# ============================================================
# Huffman Encoding — Pattern-Level Deep Dive
# ============================================================
# Huffman coding is the "merge cost" pattern applied to text
# compression: merge two lowest-frequency nodes, build a tree,
# assign shorter codes to more frequent characters.
#
# This file focuses on the pattern mechanics.
# Full algorithm reference: 02_Algorithms/02_huffman_coding.py
#
# Merge cost connection:
#   Every merge of freq(a) + freq(b) is exactly the "rope cost".
#   The total merge cost = total bits used in the encoded output.
#   Minimising merge cost = minimising encoded length. ✓
#
# Example:
#   chars = ['a','b','c','d','e','f']
#   freqs = [  5,  9, 12, 13, 16, 45]
#
#   Merge  5+ 9=14  cost=14
#   Merge 12+13=25  cost=25
#   Merge 14+16=30  cost=30
#   Merge 25+30=55  cost=55
#   Merge 45+55=100 cost=100
#   Total merge cost = 14+25+30+55+100 = 224
#   → 224 total bits to encode all 100 characters
#
# Time: O(n log n)  Space: O(n)
# ============================================================

import heapq
from typing import Dict, List, Optional, Tuple


# ----------------------------------------------------------
# Huffman Node
# ----------------------------------------------------------
class HNode:
    __slots__ = ("char", "freq", "left", "right")

    def __init__(self, char: Optional[str], freq: int):
        self.char  = char
        self.freq  = freq
        self.left:  Optional["HNode"] = None
        self.right: Optional["HNode"] = None

    def __lt__(self, other: "HNode") -> bool:
        return self.freq < other.freq


# ----------------------------------------------------------
# Build Tree + Generate Codes
# ----------------------------------------------------------
def build_tree(chars: List[str], freqs: List[int]) -> HNode:
    """Build Huffman tree using greedy merge (min-heap)."""
    heap = [HNode(c, f) for c, f in zip(chars, freqs)]
    heapq.heapify(heap)

    while len(heap) > 1:
        left  = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = HNode(None, left.freq + right.freq)
        merged.left  = left
        merged.right = right
        heapq.heappush(heap, merged)

    return heap[0]


def get_codes(root: HNode) -> Dict[str, str]:
    """DFS the tree to extract prefix codes."""
    codes: Dict[str, str] = {}

    def dfs(node: Optional[HNode], path: str) -> None:
        if node is None:
            return
        if node.char is not None:      # leaf
            codes[node.char] = path or "0"
            return
        dfs(node.left,  path + "0")
        dfs(node.right, path + "1")

    dfs(root, "")
    return codes


def merge_cost_total(freqs: List[int]) -> int:
    """
    Total bits used = total merge cost of Huffman construction.
    This is the minimum possible encoding length.
    """
    heap = freqs[:]
    heapq.heapify(heap)
    total = 0
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        total += a + b
        heapq.heappush(heap, a + b)
    return total


# ----------------------------------------------------------
# Encode / Decode
# ----------------------------------------------------------
def encode(text: str, codes: Dict[str, str]) -> str:
    return "".join(codes[ch] for ch in text)


def decode(bits: str, root: HNode) -> str:
    result = []
    node   = root
    for bit in bits:
        node = node.left if bit == "0" else node.right   # type: ignore
        if node and node.char is not None:
            result.append(node.char)
            node = root
    return "".join(result)


# ----------------------------------------------------------
# Compression ratio helper
# ----------------------------------------------------------
def compression_ratio(chars: List[str], freqs: List[int],
                       codes: Dict[str, str]) -> None:
    total_chars = sum(freqs)
    huff_bits   = sum(f * len(codes[c]) for c, f in zip(chars, freqs))
    fixed_bits  = total_chars * max(1, (len(chars) - 1).bit_length())
    ratio       = (1 - huff_bits / fixed_bits) * 100 if fixed_bits else 0.0
    print(f"  Total characters  : {total_chars}")
    print(f"  Huffman bits total: {huff_bits}")
    print(f"  Fixed-width bits  : {fixed_bits} "
          f"({max(1,(len(chars)-1).bit_length())} bits/char)")
    print(f"  Space saved       : {ratio:.1f}%")


# ----------------------------------------------------------
# Verify: merge_cost == total bits used
# ----------------------------------------------------------
def verify_merge_cost_equals_bits(chars: List[str],
                                   freqs: List[int]) -> None:
    root   = build_tree(chars, freqs)
    codes  = get_codes(root)
    bits   = sum(f * len(codes[c]) for c, f in zip(chars, freqs))
    cost   = merge_cost_total(freqs[:])
    match  = "✓" if bits == cost else "✗"
    print(f"  Huffman bits = {bits},  merge_cost = {cost}  {match}")


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("Huffman Encoding — Merge Cost Connection")
    print("=" * 55)

    chars = ['a', 'b', 'c', 'd', 'e', 'f']
    freqs = [  5,   9,  12,  13,  16,  45]

    root  = build_tree(chars, freqs)
    codes = get_codes(root)

    print("\nCharacter codes:")
    for ch in chars:
        idx = chars.index(ch)
        print(f"  '{ch}' freq={freqs[idx]:2d}  code={codes[ch]}")

    print()
    compression_ratio(chars, freqs, codes)

    print("\nVerify: total_bits == merge_cost_total")
    verify_merge_cost_equals_bits(chars, freqs)

    print("\n" + "=" * 55)
    print("Encode / Decode Round-trip")
    print("=" * 55)
    samples = ["abcdef", "fffaaa", "f"]
    for text in samples:
        enc = encode(text, codes)
        dec = decode(enc, root)
        ok  = "✓" if dec == text else "✗"
        print(f"  '{text}' → bits={len(enc)} → '{dec}'  {ok}")

    print("\n" + "=" * 55)
    print("Edge Cases")
    print("=" * 55)

    # Single character
    root2  = build_tree(["x"], [42])
    codes2 = get_codes(root2)
    enc2   = encode("xxx", codes2)
    dec2   = decode(enc2, root2)
    print(f"  Single char 'x': code={codes2['x']}, "
          f"encode 'xxx'='{enc2}', decode='{dec2}'  "
          f"{'✓' if dec2=='xxx' else '✗'}")

    # Two characters
    root3  = build_tree(["a", "b"], [3, 7])
    codes3 = get_codes(root3)
    print(f"  Two chars a(3),b(7): a={codes3['a']}, b={codes3['b']}")
    enc3 = encode("aabb", codes3)
    dec3 = decode(enc3, root3)
    print(f"  'aabb' → '{enc3}' → '{dec3}'  {'✓' if dec3=='aabb' else '✗'}")

    print("\n" + "=" * 55)
    print("Merge Cost Step-by-Step Trace")
    print("=" * 55)
    heap = freqs[:]
    heapq.heapify(heap)
    total = 0
    step  = 1
    print(f"  Initial freqs: {sorted(freqs)}")
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        total += a + b
        heapq.heappush(heap, a + b)
        print(f"  Step {step}: merge {a}+{b}={a+b}  running={total}  "
              f"heap={sorted(heap)}")
        step += 1
    print(f"  Total merge cost = {total}  (= total bits in output)")
