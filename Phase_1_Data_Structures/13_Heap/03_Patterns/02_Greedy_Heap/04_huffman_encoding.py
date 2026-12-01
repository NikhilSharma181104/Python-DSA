# ============================================================
# Huffman Encoding
# ============================================================
# Build a prefix-free binary code where more frequent
# characters get shorter codes — minimises total encoded length.
#
# Greedy: always merge the TWO nodes with lowest frequency.
# A min-heap gives the two smallest in O(log n).
#
# Example: s = "aabbbcccc"
#   Frequencies: a=2, b=3, c=4
#
# Build tree:
#   heap=[2a, 3b, 4c]
#   Step1: merge 2a + 3b → node(5)   heap=[4c, 5]
#   Step2: merge 4c + 5  → node(9)   heap=[9]  ← root
#
#   Tree:         9
#                / \
#               4c  5
#                  / \
#                 2a  3b
#
# Codes (left=0, right=1):
#   c → 0     (1 bit,  freq=4)
#   a → 10    (2 bits, freq=2)
#   b → 11    (2 bits, freq=3)
#
# Total bits: 4*1 + 2*2 + 3*2 = 14  vs  9*2=18 fixed → 22% saving
#
# Time:  O(n log n)  Space: O(n)
# ============================================================

import heapq
from typing import Optional


class HuffmanNode:
    def __init__(self, char: Optional[str], freq: int):
        self.char  = char
        self.freq  = freq
        self.left  = None
        self.right = None

    # heapq needs comparison — compare by frequency
    def __lt__(self, other: "HuffmanNode") -> bool:
        return self.freq < other.freq


def build_huffman_tree(text: str) -> Optional[HuffmanNode]:
    if not text:
        return None

    # Count frequencies
    freq_map = {}
    for ch in text:
        freq_map[ch] = freq_map.get(ch, 0) + 1

    # Build initial heap of leaf nodes
    heap = [HuffmanNode(ch, freq) for ch, freq in freq_map.items()]
    heapq.heapify(heap)

    # Merge until one root remains
    while len(heap) > 1:
        left  = heapq.heappop(heap)   # smallest
        right = heapq.heappop(heap)   # second smallest

        merged = HuffmanNode(None, left.freq + right.freq)
        merged.left  = left
        merged.right = right

        heapq.heappush(heap, merged)

    return heap[0]   # root


def get_codes(root: Optional[HuffmanNode]) -> dict:
    """Return {char: binary_code_string} by traversing the tree."""
    codes = {}

    def dfs(node: Optional[HuffmanNode], code: str) -> None:
        if node is None:
            return
        if node.char is not None:     # leaf node
            codes[node.char] = code if code else "0"   # single char edge case
            return
        dfs(node.left,  code + "0")
        dfs(node.right, code + "1")

    dfs(root, "")
    return codes


def encode(text: str, codes: dict) -> str:
    return "".join(codes[ch] for ch in text)


def decode(encoded: str, root: HuffmanNode) -> str:
    result = []
    node = root
    for bit in encoded:
        node = node.left if bit == "0" else node.right
        if node.char is not None:
            result.append(node.char)
            node = root
    return "".join(result)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    text = "aabbbcccc"
    print(f"Original text: '{text}'  ({len(text) * 8} bits fixed)")

    root  = build_huffman_tree(text)
    codes = get_codes(root)

    print("\nHuffman codes:")
    for ch, code in sorted(codes.items()):
        print(f"  '{ch}' → {code}")

    encoded = encode(text, codes)
    total_bits = len(encoded)
    print(f"\nEncoded: {encoded}")
    print(f"Encoded length: {total_bits} bits  (vs {len(text)*8} fixed)")
    print(f"Compression: {100*(1 - total_bits/(len(text)*8)):.1f}% saving")

    decoded = decode(encoded, root)
    print(f"\nDecoded: '{decoded}'  match={decoded == text}")
