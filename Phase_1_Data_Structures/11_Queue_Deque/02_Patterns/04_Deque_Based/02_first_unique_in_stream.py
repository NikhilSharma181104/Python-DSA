"""
First Unique Character in a Stream
Custom problem — LC 346 variant

Har step pe ek character stream mein aata hai.
Return karo first unique character (woh jo abhi tak sirf ek baar aaya).
Agar koi unique nahi → '#' return karo.

Input:  stream = "aababc"
Output: ["a","a","b","#","#","c"]
  After 'a': unique=[a] → 'a'
  After 'b': unique=[a,b] → 'a'
  After 'a': a is duplicate, unique=[b] → 'b'
  After 'b': b is duplicate, unique=[] → '#'
  After 'a': a is duplicate → '#'
  After 'c': unique=[c] → 'c'

Approach: OrderedDict (insertion-ordered) + freq count
Time: O(1) per character, Space: O(26)
"""

from collections import OrderedDict

# ============================================
# SOLUTION
# ============================================

def first_unique_stream(stream):
    """
    OrderedDict: insertion order maintain karta hai.
    freq: har char ki count track karo.

    On new char:
      - freq[char] += 1
      - Agar freq > 1: ordered_dict se remove
      - Agar not in dict: add karo
    First unique = dict ka first key (agar exist kare)

    Time: O(1) per char, Space: O(26)
    """
    freq = {}
    unique_queue = OrderedDict()  # maintains insertion order
    results = []

    for ch in stream:
        freq[ch] = freq.get(ch, 0) + 1

        if freq[ch] == 1:
            unique_queue[ch] = True   # pehli baar aaya → add
        elif ch in unique_queue:
            del unique_queue[ch]       # duplicate → remove

        # First unique = first key
        results.append(next(iter(unique_queue)) if unique_queue else '#')

    return results


# ============================================
# ALTERNATIVE: deque-based approach
# ============================================

from collections import deque

def first_unique_stream_deque(stream):
    """
    deque mein unique characters ka order maintain karo.
    Jab duplicate aaye → deque se clean up lazily.

    Time: O(1) amortized, Space: O(26)
    """
    freq = {}
    dq = deque()
    results = []

    for ch in stream:
        freq[ch] = freq.get(ch, 0) + 1
        if freq[ch] == 1:
            dq.append(ch)

        # Stale entries (now duplicates) remove karo from front
        while dq and freq[dq[0]] > 1:
            dq.popleft()

        results.append(dq[0] if dq else '#')

    return results


# ============================================
# TESTS
# ============================================

print("--- First Unique in Stream ---")
print(first_unique_stream("aababc"))       # ['a','a','b','#','#','c']
print(first_unique_stream("abcabc"))       # ['a','a','a','a','b','c']
print(first_unique_stream("aaa"))          # ['a','#','#']

print("\n--- Deque Approach ---")
print(first_unique_stream_deque("aababc")) # ['a','a','b','#','#','c']
