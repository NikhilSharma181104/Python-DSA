class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_ending_here = nums[0]
        max_so_far = nums[0]

        for num in nums[1:]:
            max_ending_here = max(num, max_ending_here + num)
            max_so_far = max(max_so_far, max_ending_here)

        return max_so_far

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = None
        n = 0

        for num in nums:
            if n==0:
                candidate = num
            n += (1 if num == candidate else -1)

        if nums.count(candidate) > len(nums) // 2:
            return candidate
        return None

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        low =0
        mid = 0
        high=len(nums)-1

        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1

class Solution:
    def countPrimes(self, n: int) -> int:
        if n < 3:
            return 0

        is_prime = [True] * n
        is_prime[0] = is_prime[1] = False

        for i in range(2, int(n**0.5) + 1):
            if is_prime[i]:
                for j in range(i * i, n, i):
                    is_prime[j] = False

        return sum(is_prime)
    
class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        slow = fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if fast==slow:
                break
        
        slow = nums[0]
        while slow!=fast:
            slow = nums[slow]
            fast = nums[fast]
        
        return slow