"""
Longest Substring with At Most K Distinct Characters

Problem:
At most k distinct characters wala sabse lamba substring dhundo.

Input: s = "eceba", k = 2
Output: 3 → "ece"

Input: s = "aa", k = 1
Output: 2 → "aa"
"""

# ============================================
# APPROACH: Sliding Window + HashMap
# Time: O(n), Space: O(k)
# ============================================

"""
Idea:
- Window mein distinct chars ki count track karo
- Agar distinct chars > k → left shrink karo
- Max window size track karo

"e c e b a", k=2
  ↑
  l=r=0

r=0: window={e:1}, distinct=1 ≤ 2 → max=1
r=1: window={e:1,c:1}, distinct=2 ≤ 2 → max=2
r=2: window={e:2,c:1}, distinct=2 ≤ 2 → max=3
r=3: window={e:2,c:1,b:1}, distinct=3 > 2 → shrink!
     remove s[l]='e' → {e:1,c:1,b:1} → still 3 → l++
     remove s[l]='c' → {e:1,b:1} → distinct=2 → stop, l=2
     max=max(3, 3-2+1)=max(3,2)=3
r=4: window={e:1,b:1,a:1}, distinct=3 > 2 → shrink!
     remove s[l]='e' → {b:1,a:1} → distinct=2 → stop, l=3
     max=max(3, 4-3+1)=max(3,2)=3

Answer: 3
"""

def longest_substring_k_distinct(s, k):
    if k == 0:
        return 0

    window = {}
    left = 0
    max_len = 0

    for right in range(len(s)):
        # Expand: right character add karo
        window[s[right]] = window.get(s[right], 0) + 1

        # Shrink: distinct chars > k hone pe
        while len(window) > k:
            window[s[left]] -= 1
            if window[s[left]] == 0:
                del window[s[left]]
            left += 1

        max_len = max(max_len, right - left + 1)

    return max_len

# ============================================
# TEST
# ============================================

print("--- Longest Substring with K Distinct ---")
print(longest_substring_k_distinct("eceba", 2))   # 3
print(longest_substring_k_distinct("aa", 1))      # 2
print(longest_substring_k_distinct("aabbcc", 2))  # 4
print(longest_substring_k_distinct("abcdef", 3))  # 3
print(longest_substring_k_distinct("abcdef", 6))  # 6
