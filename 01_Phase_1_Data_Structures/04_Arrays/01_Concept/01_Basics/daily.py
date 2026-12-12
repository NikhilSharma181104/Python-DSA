class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, val in enumerate(nums):
            if target - val in seen:
                return [seen[target - val], i]
            seen[val] = i
        return []

class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        greatest = -1
        for i in range(len(arr)-1, -1 ,-1):
            curr = arr[i]
            arr[i] = greatest
            greatest = max(greatest, curr)
        
        return arr

class Solution:
    def reverse(self, nums: list[int], l: int, r: int):
        while l <= r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1

    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        k = k%n

        self.reverse(nums, 0, n-1)
        self.reverse(nums, 0, k-1)
        self.reverse(nums, k, n-1)