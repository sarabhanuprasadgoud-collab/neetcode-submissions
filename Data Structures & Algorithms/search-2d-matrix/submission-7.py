class Solution:
    def binary_row_search(self, left: int, right: int, row_nums: List[int], target: int) -> int:
        while left <= right:
            mid = left + ( ( right - left ) // 2 )
            if row_nums[mid] > target:
                right = mid - 1
            elif row_nums[mid] < target:
                left = mid + 1
            else:
                return mid
        return -1
    
    def binary_col_search(self, top:int, bottom: int, columns: List[List[int]], target: int) -> int:
        while top <= bottom:
            mid = top + ( ( bottom - top ) // 2 )
            first_index, last_index = 0, len(columns[mid]) - 1
            if columns[mid][first_index] > target:
                bottom = mid - 1
            elif columns[mid][last_index] < target:
                top = mid + 1
            else:
                return self.binary_row_search(first_index, last_index, columns[mid], target)           
        return -1

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        return self.binary_col_search(0, len(matrix) - 1, matrix, target) != -1