class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = Counter(nums)
        return [num for num, _ in freq.most_common(k)]

class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        freq = Counter(nums)
        return sorted(nums, key=lambda x: (freq[x], -x))

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = None
        count = 0
        for num in nums:
            if count == 0:
                candidate = num
            if num == candidate:
                count += 1 
            else: 
                count -= 1
                
        return candidate

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq = Counter(nums)
        n = len(nums)
        for num, count in freq.items():
            if count > n // 2:
                return num
        return -1

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        return not (Counter(ransomNote) - Counter(magazine))

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        mag_count = Counter(magazine)

        for ch in ransomNote:
            if mag_count.get(ch, 0) == 0:
                return False
            mag_count[ch] -= 1

        return True

