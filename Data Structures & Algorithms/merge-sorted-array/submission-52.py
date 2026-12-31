class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        m, n, index = m - 1, n - 1, len(nums1) - 1
        while n >= 0:
            if m >= 0 and nums1[m] > nums2[n]: 
                nums1[index] = nums1[m]
                m = m - 1
            else:                   
                nums1[index] = nums2[n]
                n = n - 1
            index = index - 1