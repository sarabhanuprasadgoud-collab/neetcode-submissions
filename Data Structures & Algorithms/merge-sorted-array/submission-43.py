class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        m, n, mn = len(nums1) - len(nums2) - 1, len(nums2) - 1, len(nums1) - 1
        while m >= 0 and n >= 0:
            if nums1[m] >= nums2[n]: 
                nums1[mn] = nums1[m]
                m = m - 1
            else:                   
                nums1[mn] = nums2[n]
                n = n - 1
            mn = mn - 1
        while m >= 0:
            nums1[mn] = nums1[m]
            m = m - 1
            mn = mn - 1
        while n >= 0:
            nums1[mn] = nums2[n]
            n = n - 1
            mn = mn - 1