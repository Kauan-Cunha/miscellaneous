from typing import List

class Solution_slow:
    def trap(self, height: List[int]) -> int:
        limit = max(height)
        res = 0

        while limit > 0:
            acumulated = 0
            first = -1
            i = 0
            while height[i] < limit:
                i += 1

            for h in height[i:]:
                if h < limit:
                    acumulated += 1
                if h >= limit:
                    res += acumulated
                    acumulated = 0

            limit -= 1

        return res

class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        l_max, r_max= [0] * n, [0] * n

        maximum = 0
        for i in range(n):
            r_max[i] = maximum
            maximum = max(maximum, height[i])

        maximum = 0
        for j in range(n - 1, -1, -1):
            l_max[j] = maximum
            maximum = max(maximum, height[j])

        res = 0
        for k in range(n):
            res += max(min(l_max[k], r_max[k]) - height[k], 0)

        return res
        

sol = Solution()
print(sol.trap(height = [0,2,0,3,1,0,1,3,2,1]))