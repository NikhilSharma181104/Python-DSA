# ============================================================
# Reorganize String  (LeetCode 767 - Medium)
# ============================================================
# Rearrange characters so no two adjacent chars are the same.
# Return "" if impossible.
#
# s = "aab"  →  "aba"
# s = "aaab" →  ""   (impossible — 3 a's in 4 chars)
#
# Greedy: always pick the most frequent character that is
# NOT the same as the previous one placed.
# Max-heap by frequency gives the current most frequent in O(log k).
#
# "aab":  counts={a:2, b:1}
#   heap=[(-2,a),(-1,b)]
#   step1: pop a(freq=2), place 'a', push back (-1,a)   result="a"
#   step2: pop b(freq=1), place 'b', push back a(-1)    result="ab"
#          (can't place a again since it was last — actually b was popped)
#   step3: pop a(freq=1), place 'a'                      result="aba"
#
# Time:  O(n log k)  k = unique chars (max 26, so effectively O(n))
# Space: O(k)
# ============================================================

import heapq
from collections import Counter


def reorganize_string(s: str) -> str:
    count = Counter(s)

    # Impossible check: any char appears more than (n+1)//2 times
    max_freq = max(count.values())
    if max_freq > (len(s) + 1) // 2:
        return ""

    # Max-heap: (-frequency, char)
    max_heap = [(-freq, char) for char, freq in count.items()]
    heapq.heapify(max_heap)

    result = []
    prev_freq, prev_char = 0, ""   # last placed character

    while max_heap:
        freq, char = heapq.heappop(max_heap)

        result.append(char)

        # Re-add previous char (it's now safe to use again)
        if prev_freq < 0:
            heapq.heappush(max_heap, (prev_freq, prev_char))

        # This char becomes the "previous" for next iteration
        prev_freq = freq + 1    # +1 because freq is negative
        prev_char = char

    return "".join(result)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    tests = ["aab", "aaab", "vvvlo", "aabbcc", "aaabbc"]
    for s in tests:
        result = reorganize_string(s)
        # Verify no two adjacent chars are the same
        valid = all(result[i] != result[i+1] for i in range(len(result)-1)) if result else True
        print(f"  '{s}' → '{result}'  valid={valid}")
