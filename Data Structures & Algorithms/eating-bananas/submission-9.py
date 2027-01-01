import math
class Solution:
    def check(self, piles: List[int], rate: int, hours: int) -> int:
        for pile in piles:
            if pile > rate:
                x = pile // rate
                hours = hours - x
                if pile % rate != 0:
                    hours = hours - 1
            else:
                hours = hours - 1

        if hours >= 0:
            return 1
            
        else:
            return -1

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)

        while low < high:
            num = low + ( ( high - low ) // 2 )
            if self.check(piles, num, h) < 0:
                low = num + 1
            else:
                high = num
        return low