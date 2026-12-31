class Solution:
    def distance(self, point: List[int]) -> int:
        return (point[0] ** 2 + point[1] ** 2) ** (1/2)

    def kClosest(self, points: List[List[int]], k: int):
        return self.quickSort(points, 0, len(points) - 1)[:k]
    
    def quickSort(self, arr: List[List[int]], start: int, end: int) -> List[List[int]]:
        if end - start + 1 <= 1:
            return arr

        pivot = arr[end]
        left = start

        for i in range(start, end):
            if self.distance(arr[i]) < self.distance(pivot):
                temp = arr[left]
                arr[left] = arr[i]
                arr[i] = temp
                left = left + 1
            
        arr[end] = arr[left]
        arr[left] = pivot

        self.quickSort(arr, start, left - 1)
        self.quickSort(arr, left + 1, end)

        return arr