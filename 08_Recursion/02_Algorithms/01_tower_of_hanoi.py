# ============================================================
# Tower of Hanoi
# ============================================================
# Move n disks from source peg to destination peg using
# an auxiliary peg. Rules:
#   1. Move only one disk at a time
#   2. A larger disk cannot be placed on a smaller disk
#
# Recursive insight:
#   To move n disks from A → C:
#     1. Move top (n-1) disks from A → B  (using C as aux)
#     2. Move the nth (largest) disk from A → C
#     3. Move (n-1) disks from B → C      (using A as aux)
#
# Call tree for n=3:
#
#   hanoi(3, A→C)
#   ├── hanoi(2, A→B)
#   │   ├── hanoi(1, A→C)  → Move disk 1: A→C
#   │   ├── Move disk 2: A→B
#   │   └── hanoi(1, C→B)  → Move disk 1: C→B
#   ├── Move disk 3: A→C
#   └── hanoi(2, B→C)
#       ├── hanoi(1, B→A)  → Move disk 1: B→A
#       ├── Move disk 2: B→C
#       └── hanoi(1, A→C)  → Move disk 1: A→C
#
# Total moves for n disks = 2^n - 1
# Recurrence: T(n) = 2T(n-1) + O(1)  →  O(2^n)
# ============================================================


def tower_of_hanoi(n: int, source: str, destination: str, auxiliary: str) -> int:
    """
    Move n disks from source to destination using auxiliary.
    Returns total number of moves made.
    """
    if n == 1:
        print(f"  Move disk 1: {source} → {destination}")
        return 1

    moves = 0
    # Step 1: move n-1 disks out of the way
    moves += tower_of_hanoi(n - 1, source, auxiliary, destination)
    # Step 2: move the largest disk
    print(f"  Move disk {n}: {source} → {destination}")
    moves += 1
    # Step 3: move n-1 disks onto the largest
    moves += tower_of_hanoi(n - 1, auxiliary, destination, source)

    return moves


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    for n in [1, 2, 3, 4]:
        print(f"\nTower of Hanoi (n={n}):")
        total = tower_of_hanoi(n, "A", "C", "B")
        print(f"  Total moves: {total}  (expected: {2**n - 1})")
