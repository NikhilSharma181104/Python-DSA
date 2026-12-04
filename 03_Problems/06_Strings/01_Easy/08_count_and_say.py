"""
Count and Say
LeetCode 38 — https://leetcode.com/problems/count-and-say/

Problem:
n-th term of count-and-say sequence generate karo.

1 → "1"
2 → "11"       (one 1)
3 → "21"       (two 1s)
4 → "1211"     (one 2, one 1)
5 → "111221"   (one 1, one 2, two 1s)

Input: n = 4
Output: "1211"
"""

def count_and_say(n):
    result = "1"

    for _ in range(n - 1):
        new_result = []
        i = 0
        while i < len(result):
            ch = result[i]
            count = 1
            while i + count < len(result) and result[i + count] == ch:
                count += 1
            new_result.append(str(count) + ch)
            i += count
        result = ''.join(new_result)

    return result

print("--- Count and Say ---")
for i in range(1, 7):
    print(f"n={i}: {count_and_say(i)}")
