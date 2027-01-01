import bisect

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Lower Bound Binary Search
        left, right = 0, len(nums)

        while left < right:
            mid = left + ((right - left) // 2)
            
            if nums[mid] >= target:
                right = mid
            elif nums[mid] < target:
                left = mid + 1
        
        if left < len(nums) and nums[left] == target:
            return left
        else:
            return -1
