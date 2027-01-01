# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        return self.binary_search(1, n + 1)
        
    def binary_search(self, low: int, high: int) -> int:
        while low <= high:
            num = low + ( ( high - low ) // 2 )
            if guess(num) > 0:
                low = num + 1
            elif guess(num) < 0:
                high = num - 1
            else:
                return num
        return -1
