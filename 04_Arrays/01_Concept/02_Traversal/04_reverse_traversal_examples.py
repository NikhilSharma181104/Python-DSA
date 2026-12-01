# ============================================
# PRACTICAL EXAMPLE 1: Reverse Print
# ============================================

print("\n--- Example 1: Print in Reverse ---")

def print_reverse(arr):
    """Array ko reverse order mein print karo"""
    print("Reverse order:", end=" ")
    for i in range(len(arr)-1, -1, -1):
        print(arr[i], end=" ")
    print()

numbers = [1, 2, 3, 4, 5]
print(f"Original: {numbers}")
print_reverse(numbers)

# ============================================
# PRACTICAL EXAMPLE 2: Reverse Array (In-place)
# ============================================

print("\n--- Example 2: Reverse Array In-place ---")

def reverse_array(arr):
    """
    Array ko reverse kar do (original array change hoga)
    Two pointer technique use karenge
    """
    left = 0
    right = len(arr) - 1
    
    while left < right:
        # Swap karo
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    
    return arr

numbers = [1, 2, 3, 4, 5]
print(f"Original: {numbers}")
reverse_array(numbers)
print(f"After reverse: {numbers}")

# Time: O(n), Space: O(1) - In-place!

# ============================================
# PRACTICAL EXAMPLE 3: Check Palindrome
# ============================================

print("\n--- Example 3: Check if Palindrome ---")

def is_palindrome(arr):
    """
    Kya array palindrome hai?
    Palindrome = Same from both sides
    Example: [1,2,3,2,1] is palindrome
    """
    left = 0
    right = len(arr) - 1
    
    while left < right:
        if arr[left] != arr[right]:
            return False  # Match nahi kiya
        left += 1
        right -= 1
    
    return True  # Sab match kar gaye

arr1 = [1, 2, 3, 2, 1]
arr2 = [1, 2, 3, 4, 5]

print(f"{arr1} is palindrome? {is_palindrome(arr1)}")
print(f"{arr2} is palindrome? {is_palindrome(arr2)}")

# Time: O(n), Space: O(1)

# ============================================
# PRACTICAL EXAMPLE 4: Reverse String
# ============================================

print("\n--- Example 4: Reverse String ---")

def reverse_string(s):
    """String ko reverse karo"""
    # String ko list mein convert karo
    chars = list(s)
    
    # Reverse karo
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    
    # List ko string mein convert karo
    return ''.join(chars)

text = "Hello"
print(f"Original: {text}")
print(f"Reversed: {reverse_string(text)}")

# Python shortcut
print(f"Reversed (shortcut): {text[::-1]}")

# ============================================
# PRACTICAL EXAMPLE 5: Last N Elements
# ============================================

print("\n--- Example 5: Get Last N Elements ---")

def get_last_n(arr, n):
    """Array ke last n elements nikalo"""
    result = []
    
    # End se traverse karo
    for i in range(len(arr)-1, len(arr)-n-1, -1):
        if i >= 0:  # Valid index check
            result.append(arr[i])
    
    return result

numbers = [10, 20, 30, 40, 50, 60, 70]
print(f"Array: {numbers}")
print(f"Last 3 elements: {get_last_n(numbers, 3)}")

# Python shortcut
print(f"Last 3 (shortcut): {numbers[-3:]}")

# ============================================
# PRACTICAL EXAMPLE 6: Reverse Pairs
# ============================================

print("\n--- Example 6: Print Reverse Pairs ---")

def print_reverse_pairs(arr):
    """
    Array ke elements ko reverse order mein pairs mein print karo
    Example: [1,2,3,4,5] -> (5,4), (3,2), (1)
    """
    i = len(arr) - 1
    
    while i >= 0:
        if i > 0:
            print(f"({arr[i]}, {arr[i-1]})", end=" ")
            i -= 2
        else:
            print(f"({arr[i]})", end=" ")
            i -= 1
    print()

numbers = [1, 2, 3, 4, 5]
print(f"Array: {numbers}")
print("Reverse pairs:", end=" ")
print_reverse_pairs(numbers)

# ============================================
# PRACTICAL EXAMPLE 7: Compare from Both Ends
# ============================================

print("\n--- Example 7: Compare from Both Ends ---")

def compare_ends(arr):
    """
    Array ke dono ends se compare karo
    Useful pattern for many problems!
    """
    left = 0
    right = len(arr) - 1
    
    print("Comparing from both ends:")
    while left <= right:
        print(f"Left: {arr[left]}, Right: {arr[right]}")
        left += 1
        right -= 1

numbers = [10, 20, 30, 40, 50]
compare_ends(numbers)

# ============================================
# PRACTICAL EXAMPLE 8: Reverse Words
# ============================================

print("\n--- Example 8: Reverse Words in Sentence ---")

def reverse_words(sentence):
    """
    Sentence mein words ko reverse karo
    "Hello World" -> "World Hello"
    """
    words = sentence.split()  # Words mein split karo
    
    # Words array ko reverse karo
    left, right = 0, len(words) - 1
    while left < right:
        words[left], words[right] = words[right], words[left]
        left += 1
        right -= 1
    
    return ' '.join(words)

sentence = "Hello World Python"
print(f"Original: {sentence}")
print(f"Reversed: {reverse_words(sentence)}")

# Python shortcut
print(f"Reversed (shortcut): {' '.join(sentence.split()[::-1])}")

# ============================================
# PRACTICAL EXAMPLE 9: Reverse Subarray
# ============================================

print("\n--- Example 9: Reverse Subarray ---")

def reverse_subarray(arr, start, end):
    """
    Array ke ek part ko reverse karo
    start se end tak (inclusive)
    """
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1
    return arr

numbers = [1, 2, 3, 4, 5, 6, 7]
print(f"Original: {numbers}")
reverse_subarray(numbers, 2, 5)  # Index 2 to 5 reverse
print(f"After reversing [2:5]: {numbers}")

# ============================================
# PRACTICAL EXAMPLE 10: Reverse in Groups
# ============================================

print("\n--- Example 10: Reverse in Groups ---")

def reverse_in_groups(arr, k):
    """
    Array ko k size ke groups mein reverse karo
    Example: [1,2,3,4,5,6], k=2 -> [2,1,4,3,6,5]
    """
    n = len(arr)
    
    for i in range(0, n, k):
        # Har group ko reverse karo
        left = i
        right = min(i + k - 1, n - 1)  # Last group chhota ho sakta hai
        
        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
            right -= 1
    
    return arr

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
print(f"Original: {numbers}")
print(f"Reversed in groups of 3: {reverse_in_groups(numbers, 3)}")