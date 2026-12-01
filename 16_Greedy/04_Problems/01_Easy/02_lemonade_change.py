# ============================================================
# Lemonade Change  (LeetCode 860 - Easy)
# ============================================================
# Lemonade costs $5. Customers pay with $5, $10, or $20 bills.
# Provide correct change. Start with no cash.
# Return True if you can provide change to every customer.
#
# Greedy: greedily use the largest bill first when making change.
# For $20 → prefer to give back ($10 + $5), not ($5+$5+$5).
# Keeping $5 bills is critical (they're needed for both $10 and $20 change).
#
# bills = [5,5,5,10,20]
#   $5:  five=1
#   $5:  five=2
#   $5:  five=3
#   $10: five=2, ten=1  (give back $5)
#   $20: give $10+$5 → five=1, ten=0  ✓
# Answer: True
#
# bills = [5,5,10,10,20]
#   $5: five=1
#   $5: five=2
#   $10: five=1, ten=1
#   $10: five=0, ten=2
#   $20: need $15, have ten=2 five=0 → can give $10 but need $5 → False
# Answer: False
#
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List


def lemonade_change(bills: List[int]) -> bool:
    """
    >>> lemonade_change([5,5,5,10,20])
    True
    >>> lemonade_change([5,5,10,10,20])
    False
    >>> lemonade_change([5,5,5,5,20,20,5,5,5,5])
    True
    """
    five = ten = 0

    for bill in bills:
        if bill == 5:
            five += 1
        elif bill == 10:
            if five == 0:
                return False
            five -= 1
            ten  += 1
        else:   # bill == 20
            # Prefer $10 + $5 (uses fewer $5 bills)
            if ten > 0 and five > 0:
                ten  -= 1
                five -= 1
            elif five >= 3:
                five -= 3
            else:
                return False

    return True


if __name__ == "__main__":
    cases = [
        ([5,5,5,10,20],           True),
        ([5,5,10,10,20],          False),
        ([5,5,5,5,20,20,5,5,5,5], True),
        ([5],                     True),
        ([10],                    False),   # no change for first $10
        ([5,5,10],                True),
    ]
    for bills, exp in cases:
        r = lemonade_change(bills[:])
        print(f"  {bills} → {r}  {'✓' if r==exp else '✗'}")
