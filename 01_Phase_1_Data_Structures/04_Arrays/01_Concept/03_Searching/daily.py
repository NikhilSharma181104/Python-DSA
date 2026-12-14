class Solution:
    def findFloor(self, arr: list[int], x: int) -> int:
        
        left, right, res_idx = 0, len(arr) - 1, -1
        
        while left <= right:
            
            mid = (left + right) // 2
            
            if arr[mid] <= x:
                res_idx = mid  
                left = mid + 1
            else:
                right = mid - 1
                
        return res_idx

class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x

        left, right, res = 1, x // 2, 0
        while left <= right:
            mid = (left + right) // 2
            if mid * mid == x:
                return mid
            elif mid * mid < x:
                res = mid
                left = mid + 1
            else:
                right = mid - 1

        return res

class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x
        r = x
        while r * r > x:
            r = (r + x // r) // 2
        return r

class Solution:
    def findMin(self, nums: list[int]) -> int:
        min_num = float('inf')
        for i in nums:
            if min_num > i:
                min_num = i

        return min_num 

class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
                
        return nums[left]