# ============================================================
# Huffman Coding — Lossless Data Compression
# ============================================================
# Build an optimal prefix-free binary code for a set of
# characters with given frequencies.
#
# Greedy strategy: repeatedly merge the two nodes with the
# LOWEST frequencies into a new parent node. Assign '0' to
# the left branch and '1' to the right.
#
# chars = ['a','b','c','d','e','f']
# freqs = [ 5,  9, 12, 13, 16, 45]
#
# Merge a(5)+b(9)  → 14
# Merge c(12)+d(13)→ 25
# Merge 14  +e(16) → 30
# Merge 25  +30    → 55
# Merge f(45)+55   → 100
#
# Codes:  f→0, c→100, d→101, a→1100, b→1101, e→111
# Total bits = 45*1 + 12*3 + 13*3 + 5*4 + 9*4 + 16*3 = 224
# (vs 6 chars × 3 bits fixed = 18 bits per char × total_freq=100 chars → 300 bits)
#
# Time: O(n log n)   Space: O(n)
# ============================================================

import heapq
from typing import Dict, List, Optional, Tuple


# ----------------------------------------------------------
# Huffman Tree Node
# ----------------------------------------------------------
class HNode:
    def __init__(self, char: Optional[str], freq: int):
        self.char  = char        # None for internal nodes
        self.freq  = freq
        self.left:  Optional["HNode"] = None
        self.right: Optional["HNode"] = None

    # Min-heap comparisons on frequency
    def __lt__(self, other: "HNode") -> bool:
        return self.freq < other.freq

    def __repr__(self) -> str:
        return f"HNode(char={self.char!r}, freq={self.freq})"


# ----------------------------------------------------------
# Build Huffman Tree
# ----------------------------------------------------------
def build_huffman_tree(chars: List[str], freqs: List[int]) -> HNode:
    """
    Build and return the root of the Huffman tree.
    Greedy: always merge the two lowest-frequency nodes.
    """
    heap: List[HNode] = [HNode(c, f) for c, f in zip(chars, freqs)]
    heapq.heapify(heap)

    while len(heap) > 1:
        left  = heapq.heappop(heap)   # smallest
        right = heapq.heappop(heap)   # second smallest
        merged = HNode(None, left.freq + right.freq)
        merged.left  = left
        merged.right = right
        heapq.heappush(heap, merged)

    return heap[0]   # root


# ----------------------------------------------------------
# Generate Codes by DFS
# ----------------------------------------------------------
def generate_codes(root: HNode) -> Dict[str, str]:
    """Return a dict mapping each character to its Huffman code."""
    codes: Dict[str, str] = {}

    def dfs(node: Optional[HNode], code: str) -> None:
        if node is None:
            return
        if node.char is not None:      # leaf node
            codes[node.char] = code or "0"   # edge case: single char
            return
        dfs(node.left,  code + "0")
        dfs(node.right, code + "1")

    dfs(root, "")
    return codes


# ----------------------------------------------------------
# Encode and Decode
# ----------------------------------------------------------
def huffman_encode(text: str, codes: Dict[str, str]) -> str:
    return "".join(codes[ch] for ch in text)


def huffman_decode(encoded: str, root: HNode) -> str:
    result = []
    node   = root
    for bit in encoded:
        node = node.left if bit == "0" else node.right  # type: ignore
        if node and node.char is not None:              # leaf
            result.append(node.char)
            node = root
    return "".join(result)


# ----------------------------------------------------------
# Stats helper
# ----------------------------------------------------------
def compression_stats(chars: List[str], freqs: List[int],
                       codes: Dict[str, str]) -> None:
    total_freq  = sum(freqs)
    huffman_bits = sum(f * len(codes[c]) for c, f in zip(chars, freqs))
    fixed_bits   = total_freq * (len(chars) - 1).bit_length()
    ratio        = (1 - huffman_bits / fixed_bits) * 100 if fixed_bits else 0
    print(f"  Huffman bits : {huffman_bits}")
    print(f"  Fixed-width  : {fixed_bits}  ({(len(chars)-1).bit_length()} bits/char)")
    print(f"  Compression  : {ratio:.1f}% reduction")


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Huffman Coding ===")
    chars = ['a', 'b', 'c', 'd', 'e', 'f']
    freqs = [  5,   9,  12,  13,  16,  45]

    root  = build_huffman_tree(chars, freqs)
    codes = generate_codes(root)

    print("  Huffman codes:")
    for ch in chars:
        print(f"    '{ch}' (freq={freqs[chars.index(ch)]:2d}): {codes[ch]}")

    print()
    compression_stats(chars, freqs, codes)

    # Encode / decode round-trip
    print("\n=== Encode / Decode Round-trip ===")
    sample = "abcdef"
    encoded = huffman_encode(sample, codes)
    decoded = huffman_decode(encoded, root)
    print(f"  Original : {sample}")
    print(f"  Encoded  : {encoded}  ({len(encoded)} bits)")
    print(f"  Decoded  : {decoded}")
    print(f"  Match    : {'✓' if decoded == sample else '✗'}")

    # Edge case: single character
    print("\n=== Edge case: single character ===")
    root2  = build_huffman_tree(["x"], [7])
    codes2 = generate_codes(root2)
    print(f"  'x' code: {codes2['x']}")
    enc = huffman_encode("xxx", codes2)
    dec = huffman_decode(enc, root2)
    print(f"  'xxx' → '{enc}' → '{dec}'  {'✓' if dec=='xxx' else '✗'}")
