# ============================================================
# Fibonacci Number  (LeetCode 509 - Easy)
# ============================================================
# F(0) = 0, F(1) = 1
# F(n) = F(n-1) + F(n-2)
#
# Approach 1: Naive recursion         O(2^n) time, O(n) space
# Approach 2: Memoization (top-down)  O(n) time,   O(n) space
# Approach 3: Iterative               O(n) time,   O(1) space
# ============================================================


# Approach 1: Naive (for understanding recursion tree only)
def fib_naive(n: int) -> int:
    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


# Approach 2: Memoization
def fib_memo(n: int, memo: dict = None) -> int:
    if memo is None:
        memo = {}
    if n <= 1:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


# Approach 3: Iterative (best for production)
def fib_iterative(n: int) -> int:
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


if __name__ == "__main__":
    for n in [0, 1, 5, 10]:
        print(f"fib({n}) = {fib_iterative(n)}")
    # 0, 1, 5, 55
