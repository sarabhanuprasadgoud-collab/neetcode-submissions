class Solution:
    def binary_row_search(self, left: int, right: int, nums: List[int], target: int) -> int:
        while left <= right:
            mid = left + ( ( right - left ) // 2 )
            if nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                return mid
        return -1
    
    def binary_col_search(self, top:int, bottom: int, nums: List[List[int]], target: int) -> int:
        while top <= bottom:
            middle = top + ( ( bottom - top ) // 2 )
            low, high = 0, len(nums[middle]) - 1
            if nums[middle][0] > target:
                bottom = middle - 1
            elif nums[middle][high] < target:
                top = middle + 1
            else:
                return self.binary_row_search(low, high, nums[middle], target)           
        return -1

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        return self.binary_col_search(0, len(matrix) - 1, matrix, target) != -1