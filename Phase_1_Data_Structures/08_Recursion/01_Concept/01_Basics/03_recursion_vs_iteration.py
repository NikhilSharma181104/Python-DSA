# ============================================================
# Recursion vs Iteration
# ============================================================
# Same problem solved both ways — compare readability,
# stack usage, and performance.
# ============================================================


# ----------------------------------------------------------
# Factorial
# ----------------------------------------------------------
def factorial_recursive(n: int) -> int:
    if n == 1:
        return 1
    return n * factorial_recursive(n - 1)
    # Space: O(n) call stack

def factorial_iterative(n: int) -> int:
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
    # Space: O(1)


# ----------------------------------------------------------
# Sum 1..n
# ----------------------------------------------------------
def sum_recursive(n: int) -> int:
    if n == 0:
        return 0
    return n + sum_recursive(n - 1)

def sum_iterative(n: int) -> int:
    return n * (n + 1) // 2   # formula — O(1)


# ----------------------------------------------------------
# Fibonacci
# Recursive (naive) is O(2^n) — terrible for large n.
# Iterative is O(n) time, O(1) space.
# ----------------------------------------------------------
def fib_recursive(n: int) -> int:
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)
    # Time: O(2^n)  Space: O(n)

def fib_iterative(n: int) -> int:
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
    # Time: O(n)  Space: O(1)


# ----------------------------------------------------------
# Binary Search
# Both are O(log n) time, but recursive uses O(log n) stack.
# ----------------------------------------------------------
def binary_search_recursive(arr, target, lo, hi):
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, hi)
    else:
        return binary_search_recursive(arr, target, lo, mid - 1)

def binary_search_iterative(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("factorial  recursive:", factorial_recursive(5))   # 120
    print("factorial  iterative:", factorial_iterative(5))   # 120

    print("sum        recursive:", sum_recursive(10))        # 55
    print("sum        iterative:", sum_iterative(10))        # 55

    print("fib(10)    recursive:", fib_recursive(10))        # 55
    print("fib(10)    iterative:", fib_iterative(10))        # 55

    arr = [1, 3, 5, 7, 9, 11]
    print("bsearch    recursive:", binary_search_recursive(arr, 7, 0, len(arr)-1))  # 3
    print("bsearch    iterative:", binary_search_iterative(arr, 7))                 # 3
