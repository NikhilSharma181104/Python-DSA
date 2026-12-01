# ============================================================
# Fractional Knapsack
# ============================================================
# Given n items with weights and values, and a knapsack of
# capacity W, maximise total value. Items can be broken into
# fractions (unlike 0/1 knapsack).
#
# Greedy Strategy: sort by value/weight ratio (desc).
# Take the whole item if it fits; otherwise take the fraction
# that fills the remaining capacity.
#
# Why greedy works: taking the item with the highest ratio per
# unit weight first maximises value gained per unit of capacity
# used. No future item can outperform a fraction of a higher-
# ratio item — provable by exchange argument.
#
# items = [(60,10),(100,20),(120,30)]  capacity = 50
# Ratios: 6.0, 5.0, 4.0
# Take (60,10): remaining=40, value=60
# Take (100,20): remaining=20, value=160
# Take 20/30 of (120,30): remaining=0, value=160+80=240
#
# Time: O(n log n)  Space: O(1)
# ============================================================

from typing import List, Tuple


class Item:
    def __init__(self, value: int, weight: int):
        self.value  = value
        self.weight = weight
        self.ratio  = value / weight

    def __repr__(self) -> str:
        return f"Item(v={self.value}, w={self.weight}, r={self.ratio:.2f})"


def fractional_knapsack(capacity: int, items: List[Item]) -> float:
    """
    Return the maximum value achievable with the given capacity.
    Items are sorted by value/weight ratio in descending order.
    """
    items.sort(key=lambda x: x.ratio, reverse=True)

    total_value = 0.0
    remaining   = capacity

    for item in items:
        if remaining == 0:
            break
        if item.weight <= remaining:
            # Take the whole item
            total_value += item.value
            remaining   -= item.weight
        else:
            # Take the fraction that fills the knapsack
            fraction     = remaining / item.weight
            total_value += item.value * fraction
            remaining    = 0

    return total_value


def fractional_knapsack_with_details(capacity: int,
                                     items: List[Item]) -> Tuple[float, list]:
    """
    Return (max_value, selection_details) where selection_details is a list of
    (item, fraction_taken) for each item included.
    """
    items.sort(key=lambda x: x.ratio, reverse=True)

    total_value = 0.0
    remaining   = capacity
    taken: list = []

    for item in items:
        if remaining == 0:
            break
        if item.weight <= remaining:
            fraction     = 1.0
            total_value += item.value
            remaining   -= item.weight
        else:
            fraction     = remaining / item.weight
            total_value += item.value * fraction
            remaining    = 0
        taken.append((item, fraction))

    return total_value, taken


# ----------------------------------------------------------
# Why 0/1 Knapsack CANNOT use this greedy
# ----------------------------------------------------------
def knapsack_01_greedy_wrong(capacity: int, items: List[Item]) -> float:
    """
    Applies fractional greedy logic but refuses to break items.
    This is WRONG for 0/1 knapsack.
    """
    items.sort(key=lambda x: x.ratio, reverse=True)
    total_value = 0.0
    remaining   = capacity
    for item in items:
        if item.weight <= remaining:
            total_value += item.value
            remaining   -= item.weight
    return total_value


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== Fractional Knapsack ===")
    items    = [Item(60, 10), Item(100, 20), Item(120, 30)]
    capacity = 50

    val, details = fractional_knapsack_with_details(capacity, items[:])
    print(f"  Capacity: {capacity}")
    print(f"  Items: {items}")
    print(f"  Max value: {val}")
    for item, frac in details:
        if frac == 1.0:
            print(f"    Take full  {item}")
        else:
            print(f"    Take {frac*100:.1f}% of {item}")

    # Verify result
    assert abs(val - 240.0) < 1e-9, "Expected 240.0"
    print("  ✓ Correct\n")

    print("=== Counter-example: 0/1 knapsack with greedy ===")
    items2   = [Item(10, 5), Item(6, 4), Item(6, 4)]
    capacity2 = 8
    correct = 12   # take both (6,4) items
    greedy_ans = knapsack_01_greedy_wrong(capacity2, items2[:])
    print(f"  Items: {items2}, capacity={capacity2}")
    print(f"  Greedy (wrong): {greedy_ans}")
    print(f"  Correct (DP):   {correct}")
    print(f"  {'✗ Greedy fails here!' if greedy_ans != correct else '✓ Same'}")

    print("\n=== Additional Test Cases ===")
    cases = [
        (10, [Item(10, 2), Item(5, 3), Item(8, 5)], 21.0),   # 10+5+6*4/5=21
        (0,  [Item(60, 10)],                         0.0),
        (100,[Item(60, 10)],                         60.0),
    ]
    for cap, itms, exp in cases:
        result = fractional_knapsack(cap, itms[:])
        print(f"  capacity={cap}: {result:.4f}  {'✓' if abs(result-exp)<1e-9 else '✗'}")
