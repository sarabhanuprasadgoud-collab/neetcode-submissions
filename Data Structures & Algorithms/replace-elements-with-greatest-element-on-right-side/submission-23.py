class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        index = len(arr) - 1
        greatest = arr[index]
        arr[index] = -1
        while index > 0:
            index = index - 1
            current = arr[index]
            arr[index] = greatest
            if current > greatest:
                greatest = current
        return arr
        