# ============================================================
# Generate Parentheses
# ============================================================
# Given n pairs of parentheses, generate all combinations of
# well-formed (valid) parentheses strings.
#
# n=3  →  ["((()))","(()())","(())()","()(())","()()()"]
#
# Rules for a valid string at each position:
#   - Add '(' if open_count < n
#   - Add ')' if close_count < open_count
#
# Decision tree for n=2:
#
#              ""
#              |
#             "("          ← always start with (
#           /     \
#        "(("     "()"
#         |        |
#       "(()"    "()(
#         |        |
#       "(())"   "()()"   ← both valid
#
# Time:  O(4^n / √n)   — nth Catalan number of valid strings
# Space: O(n)           — recursion depth
# ============================================================

from typing import List


def generate_parentheses(n: int) -> List[str]:
    result = []

    def backtrack(current: str, open_count: int, close_count: int) -> None:
        # Base case: string is complete
        if len(current) == 2 * n:
            result.append(current)
            return

        # Can add '(' if we haven't used all n opens
        if open_count < n:
            backtrack(current + "(", open_count + 1, close_count)

        # Can add ')' only if there's an unmatched '('
        if close_count < open_count:
            backtrack(current + ")", open_count, close_count + 1)

    backtrack("", 0, 0)
    return result


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    for n in [1, 2, 3]:
        result = generate_parentheses(n)
        print(f"n={n} → {len(result)} combinations: {result}")
    # n=1 → 1: ["()"]
    # n=2 → 2: ["(())", "()()"]
    # n=3 → 5: ["((()))","(()())","(())()","()(())","()()()"]
