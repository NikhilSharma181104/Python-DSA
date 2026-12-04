# ============================================================
# Power of Two  (LeetCode 231 - Easy)
# ============================================================
# Given n, return True if n is a power of 2.
# Recursive insight: n is power of 2 if n > 0 AND n/2 is power of 2.
# Base case: n == 1 → True.
# ============================================================


def is_power_of_two(n: int) -> bool:
    if n <= 0:
        return False
    if n == 1:
        return True
    if n % 2 != 0:
        return False
    return is_power_of_two(n // 2)


if __name__ == "__main__":
    for n in [1, 2, 3, 4, 16, 18]:
        print(f"is_power_of_two({n}) = {is_power_of_two(n)}")
    # True, True, False, True, True, False
