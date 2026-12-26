class Solution:
    def removeElement(self, nums: List[int], val: int) -> int: 
        index = 0
        last_index = len(nums) - 1
        while (index <= last_index):
            if nums[index] != val:
                index = index + 1
            else:
                nums[index] = nums[last_index]
                nums[last_index] = None
                last_index = last_index - 1
        return last_index + 1



        