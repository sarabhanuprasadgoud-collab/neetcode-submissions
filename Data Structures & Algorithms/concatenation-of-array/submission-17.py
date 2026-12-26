class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        length = len(nums)
        ans = [None] * 2 * length
        for index in range(length):
            ans[index] = ans[length + index] = nums[index]
        return ans