# ============================================================
# What is Recursion?
# ============================================================
# A function that calls itself with a smaller input until
# it hits a base case (stopping condition).
#
# Two mandatory parts:
#   1. Base case  — stop recursing
#   2. Recursive case — call self with reduced input
# ============================================================


# ----------------------------------------------------------
# Example 1: Factorial
# factorial(n) = n * factorial(n-1),  base: factorial(1) = 1
# ----------------------------------------------------------
def factorial(n: int) -> int:
    if n == 1:                    # base case
        return 1
    return n * factorial(n - 1)  # recursive case


# ----------------------------------------------------------
# Example 2: Sum of first n natural numbers
# sum(n) = n + sum(n-1),  base: sum(0) = 0
# ----------------------------------------------------------
def sum_n(n: int) -> int:
    if n == 0:
        return 0
    return n + sum_n(n - 1)


# ----------------------------------------------------------
# Example 3: Fibonacci (tree recursion)
# fib(n) = fib(n-1) + fib(n-2),  base: fib(0)=0, fib(1)=1
# Time: O(2^n)  ← two calls per level, exponential
# ----------------------------------------------------------
def fib(n: int) -> int:
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


# ----------------------------------------------------------
# Example 4: Print 1 to n (head recursion — call first)
# ----------------------------------------------------------
def print_1_to_n(n: int) -> None:
    if n == 0:
        return
    print_1_to_n(n - 1)   # recurse first
    print(n)               # then print on the way back up


# ----------------------------------------------------------
# Example 5: Print n to 1 (tail recursion — print first)
# ----------------------------------------------------------
def print_n_to_1(n: int) -> None:
    if n == 0:
        return
    print(n)               # print first
    print_n_to_1(n - 1)   # then recurse


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("factorial(5) =", factorial(5))   # 120
    print("sum_n(5)     =", sum_n(5))       # 15
    print("fib(7)       =", fib(7))         # 13

    print("\nprint_1_to_n(5):")
    print_1_to_n(5)   # 1 2 3 4 5

    print("\nprint_n_to_1(5):")
    print_n_to_1(5)   # 5 4 3 2 1
