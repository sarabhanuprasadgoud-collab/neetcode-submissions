class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        p1, p2, p3 = len(nums1) - len(nums2) - 1, len(nums2) - 1, len(nums1) - 1
        while p1 >= 0 and p2 >= 0:      # p1 = 1 p2 = 1 p3 
            print(nums1, nums2, p1, nums1[p1], p2, nums2[p2], p3, nums1[p3], nums1[p1] < nums1[p2])      
            if nums1[p1] >= nums2[p2]: 
                nums1[p3] = nums1[p1]
                p1 = p1 - 1
            else:                   
                nums1[p3] = nums2[p2]
                p2 = p2 - 1
            p3 = p3 - 1
        print(p1, p2, p3)
        while p1 >= 0:
            nums1[p3] = nums1[p1]
            p1 = p1 - 1
            p3 = p3 - 1
        while p2 >= 0:
            nums1[p3] = nums2[p2]
            p2 = p2 - 1
            p3 = p3 - 1