"""
Decode Ways
LeetCode 91 — https://leetcode.com/problems/decode-ways/

'A' = 1, 'B' = 2, ..., 'Z' = 26
Given a string of digits, count the number of ways to decode it.

Input:  "12"
Output: 2  ("AB" = 1+2, "L" = 12)

Input:  "226"
Output: 3  ("BZ"=2+26, "VF"=22+6, "BBF"=2+2+6)

Input:  "06"
Output: 0  (leading zero — invalid)

Approach: DP
- dp[i] = number of ways to decode s[0:i]
- Single digit: dp[i] += dp[i-1] if s[i-1] != '0'
- Two digits: dp[i] += dp[i-2] if 10 <= int(s[i-2:i]) <= 26

Time: O(n)
Space: O(n) → can be O(1) with two variables
"""

# ============================================
# SOLUTION: DP Array
# ============================================

def num_decodings(s):
    """
    dp[i] = ways to decode s[0:i]
    dp[0] = 1 (empty string = 1 way)
    dp[1] = 0 if s[0]=='0' else 1

    For i >= 2:
      one_digit  = s[i-1]       (last 1 char)
      two_digits = s[i-2:i]     (last 2 chars)

      if one_digit != '0':  dp[i] += dp[i-1]
      if 10 <= two_digits <= 26: dp[i] += dp[i-2]

    Time: O(n)
    Space: O(n)
    """
    if not s or s[0] == '0':
        return 0

    n = len(s)
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1

    for i in range(2, n + 1):
        one_digit  = int(s[i - 1])
        two_digits = int(s[i - 2:i])

        if one_digit != 0:
            dp[i] += dp[i - 1]

        if 10 <= two_digits <= 26:
            dp[i] += dp[i - 2]

    return dp[n]


# ============================================
# OPTIMIZED: O(1) Space
# ============================================

def num_decodings_o1(s):
    """
    Sirf prev2 aur prev1 track karo.
    Time: O(n), Space: O(1)
    """
    if not s or s[0] == '0':
        return 0

    prev2 = 1   # dp[i-2]
    prev1 = 1   # dp[i-1]

    for i in range(2, len(s) + 1):
        curr = 0
        one_digit  = int(s[i - 1])
        two_digits = int(s[i - 2:i])

        if one_digit != 0:
            curr += prev1
        if 10 <= two_digits <= 26:
            curr += prev2

        prev2 = prev1
        prev1 = curr

    return prev1


# ============================================
# TRACE
# ============================================

print("--- Trace: '226' ---")
s = "226"
n = len(s)
dp = [0] * (n + 1)
dp[0] = 1
dp[1] = 1
print(f"dp[0]=1 (base), dp[1]=1 ('{s[0]}')")

for i in range(2, n + 1):
    one_digit  = int(s[i - 1])
    two_digits = int(s[i - 2:i])
    if one_digit != 0:
        dp[i] += dp[i - 1]
        print(f"  dp[{i}] += dp[{i-1}]={dp[i-1]}  (one_digit='{s[i-1]}')")
    if 10 <= two_digits <= 26:
        dp[i] += dp[i - 2]
        print(f"  dp[{i}] += dp[{i-2}]={dp[i-2]}  (two_digits='{s[i-2:i]}')")
    print(f"  dp[{i}] = {dp[i]}")

print(f"Answer: {dp[n]}")


# ============================================
# TESTS
# ============================================

print("\n--- Decode Ways ---")
print(num_decodings("12"))    # 2
print(num_decodings("226"))   # 3
print(num_decodings("06"))    # 0
print(num_decodings("0"))     # 0
print(num_decodings("10"))    # 1  ("J")
print(num_decodings("11106")) # 2

print("\n--- O(1) Space ---")
print(num_decodings_o1("12"))    # 2
print(num_decodings_o1("226"))   # 3
