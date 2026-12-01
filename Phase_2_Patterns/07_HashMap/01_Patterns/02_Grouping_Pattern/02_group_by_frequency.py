"""
Group Elements by Frequency
Array ke elements ko unki frequency ke basis pe group karo.

Input: arr = [1, 1, 2, 2, 2, 3, 4, 4]
Output: {1: [3], 2: [1, 4], 3: [2]}
        (frequency: [elements with that frequency])
"""

from collections import Counter, defaultdict

# ============================================
# APPROACH: Counter + defaultdict
# Time: O(n), Space: O(n)
# ============================================

def group_by_frequency(arr):
    """
    Step 1: Har element ki frequency nikalo
    Step 2: Frequency ko key banao, elements ko group karo
    """
    freq = Counter(arr)   # {element: frequency}

    groups = defaultdict(list)
    for element, count in freq.items():
        groups[count].append(element)

    return dict(groups)

# ============================================
# VARIATION: Elements with unique frequency
# ============================================

def unique_frequency_elements(arr):
    """
    Sirf wo elements return karo jinki frequency unique hai
    (koi doosra element same frequency nahi rakhta)

    Input: arr = [1, 1, 2, 2, 2, 3]
    freq = {1:2, 2:3, 3:1} → saari frequencies unique → return all
    """
    freq = Counter(arr)
    freq_count = Counter(freq.values())   # frequency ki frequency

    return [num for num, count in freq.items() if freq_count[count] == 1]

# ============================================
# VARIATION: Sort by frequency then value
# ============================================

def sort_by_freq_then_value(arr):
    """
    Input: arr = [4, 5, 6, 5, 4, 3]
    Output: [3, 6, 4, 4, 5, 5]
    (frequency ascending, then value ascending for ties)
    """
    freq = Counter(arr)
    return sorted(arr, key=lambda x: (freq[x], x))

# ============================================
# TEST
# ============================================

print("--- Group by Frequency ---")
arr = [1, 1, 2, 2, 2, 3, 4, 4]
result = group_by_frequency(arr)
print(f"arr = {arr}")
for freq, elements in sorted(result.items()):
    print(f"  frequency {freq}: {sorted(elements)}")

print("\n--- Unique Frequency Elements ---")
print(unique_frequency_elements([1, 1, 2, 2, 2, 3]))  # [1, 2, 3] (all unique freq)
print(unique_frequency_elements([3, 3, 3, 2, 2, 1]))  # same

print("\n--- Sort by Frequency then Value ---")
print(sort_by_freq_then_value([4, 5, 6, 5, 4, 3]))  # [3, 6, 4, 4, 5, 5]
print(sort_by_freq_then_value([1, 1, 2, 2, 3]))      # [3, 1, 1, 2, 2]
