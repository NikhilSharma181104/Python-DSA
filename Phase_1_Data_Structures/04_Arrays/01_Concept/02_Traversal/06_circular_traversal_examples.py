# ============================================
# PRACTICAL EXAMPLE 1: Rotate Array
# ============================================

print("\n--- Example 1: Rotate Array Right ---")

def rotate_right(arr, k):
    """
    Array ko k positions right rotate karo
    [1,2,3,4,5] rotate by 2 -> [4,5,1,2,3]
    """
    n = len(arr)
    k = k % n  # Agar k > n hai to optimize karo
    
    result = []
    
    # Start from (n-k) position
    for i in range(n):
        index = (n - k + i) % n
        result.append(arr[index])
    
    return result

numbers = [1, 2, 3, 4, 5]
print(f"Original: {numbers}")
print(f"Rotate right by 2: {rotate_right(numbers, 2)}")
print(f"Rotate right by 7: {rotate_right(numbers, 7)}")  # Same as 2

# ============================================
# PRACTICAL EXAMPLE 2: Rotate Array Left
# ============================================

print("\n--- Example 2: Rotate Array Left ---")

def rotate_left(arr, k):
    """
    Array ko k positions left rotate karo
    [1,2,3,4,5] rotate by 2 -> [3,4,5,1,2]
    """
    n = len(arr)
    k = k % n
    
    result = []
    
    # Start from k position
    for i in range(n):
        index = (k + i) % n
        result.append(arr[index])
    
    return result

numbers = [1, 2, 3, 4, 5]
print(f"Original: {numbers}")
print(f"Rotate left by 2: {rotate_left(numbers, 2)}")

# ============================================
# PRACTICAL EXAMPLE 3: Circular Next Element
# ============================================

print("\n--- Example 3: Next Element (Circular) ---")

def get_next_circular(arr, index):
    """Current index ka next element (circular)"""
    n = len(arr)
    next_index = (index + 1) % n
    return arr[next_index]

def get_prev_circular(arr, index):
    """Current index ka previous element (circular)"""
    n = len(arr)
    prev_index = (index - 1 + n) % n  # +n to handle negative
    return arr[prev_index]

arr = [10, 20, 30, 40, 50]
print(f"Array: {arr}")
print(f"Next of index 4: {get_next_circular(arr, 4)}")  # 10 (wraps around)
print(f"Prev of index 0: {get_prev_circular(arr, 0)}")  # 50 (wraps around)

# ============================================
# PRACTICAL EXAMPLE 4: Circular Buffer
# ============================================

print("\n--- Example 4: Circular Buffer (Queue) ---")

class CircularBuffer:
    """
    Circular buffer implementation
    Fixed size buffer jo circular manner mein kaam karta hai
    """
    def __init__(self, size):
        self.buffer = [None] * size
        self.size = size
        self.head = 0  # Write position
        self.count = 0  # Current elements
    
    def add(self, item):
        """Buffer mein item add karo"""
        self.buffer[self.head] = item
        self.head = (self.head + 1) % self.size  # Circular increment
        if self.count < self.size:
            self.count += 1
    
    def display(self):
        """Buffer ko display karo"""
        print("Buffer:", self.buffer)
        print(f"Head at index: {self.head}, Count: {self.count}")

# Test circular buffer
cb = CircularBuffer(5)
print("Adding elements to circular buffer:")
for i in range(1, 8):
    cb.add(i)
    cb.display()
    print()

# ============================================
# PRACTICAL EXAMPLE 5: Josephus Problem
# ============================================

print("\n--- Example 5: Josephus Problem (Simplified) ---")

def josephus(n, k):
    """
    n log circle mein khade hain
    Har k-th person eliminate hota hai
    Last person kaun bachega?
    """
    people = list(range(1, n + 1))
    index = 0
    
    print(f"Starting with {n} people: {people}")
    
    while len(people) > 1:
        # k-1 steps aage jao (circular)
        index = (index + k - 1) % len(people)
        eliminated = people.pop(index)
        print(f"Eliminated: {eliminated}, Remaining: {people}")
        # Index adjust karo after removal
        if index == len(people):
            index = 0
    
    return people[0]

print("\nJosephus Problem (n=5, k=2):")
survivor = josephus(5, 2)
print(f"Survivor: {survivor}")

# ============================================
# PRACTICAL EXAMPLE 6: Circular Print Pattern
# ============================================

print("\n--- Example 6: Circular Print Pattern ---")

def circular_pattern(arr, rounds):
    """
    Array ko rounds baar circular print karo
    """
    n = len(arr)
    total = n * rounds
    
    for i in range(total):
        index = i % n
        print(arr[index], end=" ")
        if (i + 1) % n == 0:  # Har round ke baad newline
            print()

arr = [1, 2, 3, 4]
print(f"Array: {arr}")
print("Print 3 complete rounds:")
circular_pattern(arr, 4)

# ============================================
# PRACTICAL EXAMPLE 7: Find Next Greater (Circular)
# ============================================

print("\n--- Example 7: Next Greater Element (Circular) ---")

def next_greater_circular(arr):
    """
    Har element ke liye next greater element dhundo (circular)
    [4,5,2,25] -> [5,25,25,-1]
    But circular: [4,5,2,25] -> [5,25,25,4]
    """
    n = len(arr)
    result = [-1] * n
    
    for i in range(n):
        # Circular traverse karo
        for j in range(1, n):
            next_index = (i + j) % n
            if arr[next_index] > arr[i]:
                result[i] = arr[next_index]
                break
    
    return result

arr = [4, 5, 2, 25]
print(f"Array: {arr}")
print(f"Next greater (circular): {next_greater_circular(arr)}")

# ============================================
# PRACTICAL EXAMPLE 8: Circular Subarray Sum
# ============================================

print("\n--- Example 8: Maximum Circular Subarray Sum ---")

def max_circular_sum(arr):
    """
    Maximum subarray sum (circular array mein)
    Normal max subarray + circular case
    """
    n = len(arr)
    
    # Case 1: Normal maximum subarray (Kadane's algorithm)
    max_kadane = arr[0]
    current_max = arr[0]
    
    for i in range(1, n):
        current_max = max(arr[i], current_max + arr[i])
        max_kadane = max(max_kadane, current_max)
    
    # Case 2: Circular maximum
    # Total sum - minimum subarray sum
    total_sum = sum(arr)
    
    # Minimum subarray
    min_kadane = arr[0]
    current_min = arr[0]
    
    for i in range(1, n):
        current_min = min(arr[i], current_min + arr[i])
        min_kadane = min(min_kadane, current_min)
    
    max_circular = total_sum - min_kadane
    
    # Edge case: Agar sab negative hain
    if max_circular == 0:
        return max_kadane
    
    return max(max_kadane, max_circular)

arr = [8, -8, 9, -9, 10, -11, 12]
print(f"Array: {arr}")
print(f"Max circular subarray sum: {max_circular_sum(arr)}")