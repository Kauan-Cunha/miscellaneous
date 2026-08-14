from typing import List

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_cars:List = list(zip(position, speed))
        sorted_cars.sort(key= lambda x: x[0])

        res, i = 1, 0
        while i < len(position) - 1:
            t0 = (target - sorted_cars[i][0])/sorted_cars[i][1] 
            t1 = (target - sorted_cars[i + 1][0])/sorted_cars[i + 1][1]
            if t0 > t1:
                res += 1

            i += 1

        return res

sol = Solution()
print(sol.carFleet(target=10, position=[0,4,2], speed=[2,1,3]))