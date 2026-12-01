"""
Count Subarrays with XOR Equal to K
LeetCode / GFG
Difficulty: Medium

Count subarrays whose XOR = k.

Test Cases:
1. arr=[4,2,2,6,4], k=6  -> 4
2. arr=[5,6,7,8,9], k=5  -> 2
3. arr=[1,2,3], k=2      -> 2
"""

# ============================================================
# BRUTE FORCE
# Time: O(n²) | Space: O(1)
# Try every subarray, XOR all elements, count matches
# ============================================================
def count_subarrays_xor_brute(arr, k):
    count = 0
    n = len(arr)
    for i in range(n):
        xor = 0
        for j in range(i, n):
            xor ^= arr[j]
            if xor == k:
                count += 1
    return count

# ============================================================
# BETTER — Prefix XOR Array + Nested Loop
# Time: O(n²) | Space: O(n)
# Improvement: precompute prefix XOR. XOR of [i..j] = prefix[j+1]^prefix[i].
# Still O(n²) pairs but avoids recomputing XOR from scratch.
# ============================================================
def count_subarrays_xor_prefix(arr, k):
    n = len(arr)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i+1] = prefix[i] ^ arr[i]
    count = 0
    for i in range(n + 1):
        for j in range(i + 1, n + 1):
            if prefix[j] ^ prefix[i] == k:
                count += 1
    return count

# ============================================================
# OPTIMAL — Prefix XOR + HashMap
# Time: O(n) | Space: O(n)
# Improvement: for each prefix XOR at j, we need prefix[i] = prefix[j]^k.
# Store prefix XOR frequencies in a map. Single pass — O(n).
# Exact mirror of the prefix sum + hashmap trick.
# ============================================================
def count_subarrays_xor(arr, k):
    count = 0
    xor = 0
    seen = {0: 1}

    for num in arr:
        xor ^= num
        count += seen.get(xor ^ k, 0)
        seen[xor] = seen.get(xor, 0) + 1

    return count


print(count_subarrays_xor([4,2,2,6,4], 6))  # 4
print(count_subarrays_xor([5,6,7,8,9], 5))  # 2
print(count_subarrays_xor([1,2,3], 2))       # 2
