from typing import List
import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def num_hour(k):
            if k == 0: return 0
            
            res = 0
            for p in piles:
                res += math.ceil(p / k)

            return res

        result = max(piles)
        i, j = 0, result
        while i < j:
            half = i + (j - i)//2
            curr_h = num_hour(half)
            if curr_h <= h:
                result = min(result, half)
                j = half - 1
            elif curr_h > h:
                i = half + 1

        return result

sol = Solution()
print(sol.minEatingSpeed(piles = [1,4,3,2], h = 9))