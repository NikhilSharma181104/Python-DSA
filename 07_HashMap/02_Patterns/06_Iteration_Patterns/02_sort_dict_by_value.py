"""
Sort Characters By Frequency
LeetCode 451 — https://leetcode.com/problems/sort-characters-by-frequency/

Input:  "tree"
Output: "eert"  (e appears 2 times, r and t appear 1 time)

Input:  "cccaaa"
Output: "cccaaa" or "aaaccc"

Input:  "Aabb"
Output: "bbAa" or "bbaA"

Approach: Frequency count → sort by frequency → rebuild string

Time: O(n log n)
Space: O(n)
"""

from collections import Counter

# ============================================
# SOLUTION
# ============================================

def frequency_sort(s):
    """
    Step 1: Count frequency of each character
    Step 2: Sort characters by frequency (descending)
    Step 3: Rebuild string — each char repeated freq times

    Time: O(n log n) — sorting
    Space: O(n) — freq map + result
    """
    freq = Counter(s)

    # Sort by frequency descending
    sorted_chars = sorted(freq.keys(), key=lambda c: freq[c], reverse=True)

    # Rebuild
    result = ""
    for ch in sorted_chars:
        result += ch * freq[ch]

    return result


# ============================================
# OPTIMIZED: Using most_common
# ============================================

def frequency_sort_v2(s):
    """
    Counter.most_common() already gives sorted order.
    Time: O(n log n), Space: O(n)
    """
    freq = Counter(s)
    return "".join(ch * count for ch, count in freq.most_common())


# ============================================
# TRACE
# ============================================

print("--- Trace: 'tree' ---")
s = "tree"
freq = Counter(s)
print(f"Frequency: {dict(freq)}")
sorted_chars = sorted(freq.keys(), key=lambda c: freq[c], reverse=True)
print(f"Sorted chars: {sorted_chars}")
result = "".join(ch * freq[ch] for ch in sorted_chars)
print(f"Result: '{result}'")


# ============================================
# TESTS
# ============================================

print("\n--- Sort Characters By Frequency ---")
print(frequency_sort("tree"))     # "eert" or "eetr"
print(frequency_sort("cccaaa"))   # "cccaaa" or "aaaccc"
print(frequency_sort("Aabb"))     # "bbAa" or "bbaA"

print("\n--- Using most_common ---")
print(frequency_sort_v2("tree"))
print(frequency_sort_v2("cccaaa"))
