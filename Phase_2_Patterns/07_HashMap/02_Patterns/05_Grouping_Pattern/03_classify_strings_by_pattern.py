"""
Classify Strings by Pattern
Strings ko unke structural pattern ke basis pe group karo.

Idea: Har string ko ek normalized pattern mein convert karo.
Same pattern wali strings ek group mein aayengi.

Input: words = ["aab", "xxy", "bba", "yyx", "abc", "xyz"]
Output:
  Group 1: ["aab", "xxy", "bba", "yyx"]  → pattern "aab" (two same + one diff)
  Group 2: ["abc", "xyz"]                 → pattern "abc" (all different)
"""

from collections import defaultdict

# ============================================
# NORMALIZE: String ko pattern mein convert karo
# ============================================

"""
Normalization:
- Pehli baar dekhe gaye character ko 0, 1, 2... assign karo
- Yeh pattern string ka "fingerprint" hai

"aab" → a=0, a=0, b=1 → "001"
"xxy" → x=0, x=0, y=1 → "001"  ← same pattern!
"bba" → b=0, b=0, a=1 → "001"  ← same pattern!
"abc" → a=0, b=1, c=2 → "012"
"xyz" → x=0, y=1, z=2 → "012"  ← same pattern!
"""

def normalize(s):
    """
    String ko normalized pattern mein convert karo
    "aab" → "0,0,1"
    """
    mapping = {}
    counter = 0
    pattern = []
    for ch in s:
        if ch not in mapping:
            mapping[ch] = counter
            counter += 1
        pattern.append(str(mapping[ch]))
    return ','.join(pattern)

def classify_by_pattern(words):
    groups = defaultdict(list)
    for word in words:
        key = normalize(word)
        groups[key].append(word)
    return list(groups.values())

# ============================================
# VARIATION: Isomorphic string groups
# ============================================

def group_isomorphic(words):
    """
    Isomorphic strings ko group karo
    (same structure, different characters)
    """
    return classify_by_pattern(words)

# ============================================
# TEST
# ============================================

print("--- Normalize Examples ---")
test_words = ["aab", "xxy", "bba", "yyx", "abc", "xyz", "mno"]
for w in test_words:
    print(f"  '{w}' → pattern: '{normalize(w)}'")

print("\n--- Classify by Pattern ---")
words = ["aab", "xxy", "bba", "yyx", "abc", "xyz"]
groups = classify_by_pattern(words)
for i, group in enumerate(groups, 1):
    print(f"  Group {i}: {group}")

print("\n--- More Examples ---")
words2 = ["foo", "bar", "baz", "abb", "moo", "too"]
groups2 = classify_by_pattern(words2)
for i, group in enumerate(groups2, 1):
    print(f"  Group {i}: {group}")
# foo, moo, too → "0,1,1" pattern
# bar, baz → "0,1,2" pattern
# abb → "0,1,1" pattern (same as foo group!)
