# ============================================================
# Types of Recursion
# ============================================================
# 1. Linear   — one call, simple chain
# 2. Tail     — recursive call is the LAST thing done
# 3. Head     — recursive call is the FIRST thing done
# 4. Tree     — two or more recursive calls (branches)
# 5. Mutual   — two functions call each other
# ============================================================


# ----------------------------------------------------------
# 1. Linear Recursion
#    One recursive call per invocation.
#    Stack depth = n  →  O(n) space
# ----------------------------------------------------------
def linear_sum(n: int) -> int:
    if n == 0:
        return 0
    return n + linear_sum(n - 1)


# ----------------------------------------------------------
# 2. Tail Recursion
#    Recursive call is the LAST operation — no pending work
#    after the call returns. Compilers can optimise this
#    (TCO) to use O(1) stack. Python does NOT do TCO.
# ----------------------------------------------------------
def tail_factorial(n: int, accumulator: int = 1) -> int:
    if n == 0:
        return accumulator
    return tail_factorial(n - 1, n * accumulator)  # last op = recursive call


# ----------------------------------------------------------
# 3. Head Recursion
#    Recursive call is the FIRST operation — work happens
#    on the way BACK UP the call stack.
# ----------------------------------------------------------
def head_print(n: int) -> None:
    if n == 0:
        return
    head_print(n - 1)   # recurse first (head)
    print(n, end=" ")   # work happens on the way back


# ----------------------------------------------------------
# 4. Tree Recursion
#    Each call spawns 2+ recursive calls → call tree.
#    Time: O(2^n),  Space: O(n) stack depth
# ----------------------------------------------------------
def tree_fib(n: int) -> int:
    """
    Call tree for tree_fib(4):

              fib(4)
             /      \\
          fib(3)   fib(2)
          /    \\   /    \\
       fib(2) fib(1) fib(1) fib(0)
       /    \\
    fib(1) fib(0)
    """
    if n <= 1:
        return n
    return tree_fib(n - 1) + tree_fib(n - 2)


# ----------------------------------------------------------
# 5. Mutual Recursion
#    f() calls g(), g() calls f().
# ----------------------------------------------------------
def is_even(n: int) -> bool:
    if n == 0:
        return True
    return is_odd(n - 1)

def is_odd(n: int) -> bool:
    if n == 0:
        return False
    return is_even(n - 1)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("linear_sum(5)         =", linear_sum(5))        # 15
    print("tail_factorial(5)     =", tail_factorial(5))     # 120
    print("tree_fib(7)           =", tree_fib(7))           # 13
    print("is_even(4), is_odd(3) =", is_even(4), is_odd(3)) # True True

    print("\nhead_print(5):", end=" ")
    head_print(5)   # 1 2 3 4 5
