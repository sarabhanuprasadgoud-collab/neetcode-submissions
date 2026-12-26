class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        last_index = len(arr) - 1
        right_max = -1
        for index in range(last_index, -1, -1):
            original = arr[index]
            arr[index] = right_max
            if original > right_max:
                right_max = original
        return arr
        