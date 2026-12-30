class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n <= 0:
            return False
        if n == 1:
            return True
        if n % 2 != 0:
            return False
        return self.isPowerOfTwo(n // 2)

class Solution:
    def reverseString(self, s: list[str]) -> None:
        def helper(lo: int, hi: int) -> None:
            if lo >= hi:
                return
            s[lo], s[hi] = s[hi], s[lo]
            helper(lo + 1, hi - 1)

        helper(0, len(s) - 1)
        
class Solution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        
        return self.fib(n-1) + self.fib(n-2)

class Solution:
    def fib_memo(self, n: int, memo: dict = None) -> int:
        if memo is None:
            memo = {}
        if n <= 1:
            return n
        if n in memo:
            return memo[n]
        memo[n] = self.fib_memo(n - 1, memo) + self.fib_memo(n - 2, memo)
        return memo[n]

    def fib(self, n: int) -> int:
        return self.fib_memo(n)