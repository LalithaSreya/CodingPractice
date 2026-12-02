import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)
        while low < high:
            hrs = 0
            mid = (low+high)//2
            for pile in piles:
                hrs+=math.ceil(pile/mid)
            if hrs > h:
                low = mid+1
            else: 
                high = mid
        return low



        