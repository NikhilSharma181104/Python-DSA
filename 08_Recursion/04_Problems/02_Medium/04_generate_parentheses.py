# ============================================================
# Generate Parentheses  (LeetCode 22 - Medium)
# ============================================================
# See 02_Algorithms/03_generate_parentheses.py for explanation.
# ============================================================
from typing import List


def generate_parenthesis(n: int) -> List[str]:
    result = []

    def backtrack(current: str, open_count: int, close_count: int) -> None:
        if len(current) == 2 * n:
            result.append(current)
            return
        if open_count < n:
            backtrack(current + "(", open_count + 1, close_count)
        if close_count < open_count:
            backtrack(current + ")", open_count, close_count + 1)

    backtrack("", 0, 0)
    return result


if __name__ == "__main__":
    print(generate_parenthesis(3))
    # ["((()))","(()())","(())()","()(())","()()()"]
