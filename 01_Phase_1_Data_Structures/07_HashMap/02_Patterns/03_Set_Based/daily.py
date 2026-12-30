class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        
        return False

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(nums) != len(set(nums))

class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        l_seen = {}
        for i,num in enumerate(nums):
            if num in l_seen and i - l_seen[num] <= k:
                return True
            l_seen[num] = i

        return False

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0
        
        num_set = set(nums)
        max_length = 0

        for num in num_set:
            if num - 1 not in num_set:
                current = num
                length = 1

                while current + 1 in num_set:
                    current += 1
                    length += 1
                
                max_length = max(max_length, length)
        
        return max_length

class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        return list(set(nums1) & set(nums2))

class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        freq1 = Counter(nums1)
        res = []

        for num in nums2:
            if freq1.get(num, 0) > 0:
                res.append(num)
                freq1[num] -= 1
        
        return res