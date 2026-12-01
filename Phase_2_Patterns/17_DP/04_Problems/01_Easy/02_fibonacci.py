# ============================================================
# Fibonacci Number  (LeetCode 509 - Easy)
# ============================================================
# F(n) = F(n-1) + F(n-2),  F(0)=0, F(1)=1
# Space-optimised: O(1)
# ============================================================

def fib(n: int) -> int:
    if n <= 1: return n
    prev2, prev1 = 0, 1
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev2 + prev1
    return prev1

if __name__ == "__main__":
    for n, exp in [(0,0),(1,1),(5,5),(10,55)]:
        r = fib(n)
        print(f"  fib({n})={r}  {'✓' if r==exp else '✗'}")
