class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement], i]

            seen[num] = i

        return []

class Solution:
    def fourSumCount(self, nums1: list[int], nums2: list[int], nums3: list[int], nums4: list[int]) -> int:
        ab_sums = defaultdict(int)

        for a in nums1:
            for b in nums2:
                ab_sums[a + b] += 1

        count = 0
        for c in nums3:
            for d in nums4:
                complement = -(c + d)
                count += ab_sums[complement]

        return count

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_count = defaultdict(int)
        prefix_count[0] = 1

        prefix_sum = 0
        count = 0

        for num in nums:
            prefix_sum += num
            count += prefix_count[prefix_sum - k]
            prefix_count[prefix_sum] += 1

        return count