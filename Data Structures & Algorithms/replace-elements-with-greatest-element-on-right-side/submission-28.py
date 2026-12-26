class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        right_max = -1
        for index in range(len(arr) - 1, -1, -1):
            original = arr[index]
            arr[index] = right_max
            if original > right_max:
                right_max = original
        return arr
        