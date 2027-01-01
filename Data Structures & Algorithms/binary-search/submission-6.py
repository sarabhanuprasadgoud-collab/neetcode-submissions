import bisect

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Upper Bound Binary Search
        left, right = 0, len(nums)

        while left < right:
            mid = left + ((right - left) // 2)
            
            if nums[mid] > target:
                right = mid
            elif nums[mid] <= target:
                left = mid + 1
        
        if left and nums[left - 1] == target:
            return left - 1
        else:
            return -1
