class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        counts_bucket = [0] * 3
        for num in nums:
            counts_bucket[num] += 1
        index = 0
        for num in range(len(counts_bucket)):
            for _ in range(counts_bucket[num]):
                nums[index] = num
                index = index + 1
        return nums