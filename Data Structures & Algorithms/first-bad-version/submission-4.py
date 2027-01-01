# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        while left < right:
            num = left +  ( ( right - left ) // 2 )
            if isBadVersion(num):
                right = num
            else:
                left = num + 1
        return left
        # No way the bad version does not exists
        # return -1