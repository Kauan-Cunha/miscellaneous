from typing import List

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_cars:List = list(zip(position, speed))
        sorted_cars.sort(key= lambda x: x[0])
        n = len(position)

        #time_vec
        times = []
        for i in range(n):
            times.append((target - sorted_cars[i][0])/sorted_cars[i][1])
        
        #maximum_vec
        maximus, curr_max = [-1] * n, -1
        for i in range(n - 1, -1, -1):
            if curr_max <= times[i]:
                curr_max = times[i]
            maximus[i] = curr_max
            
        #calculate the flees.
        res = 1 
        for i in range(n - 1):
            if maximus[i] > maximus[i + 1]:
                res += 1
        
        return res
            

sol = Solution()
print(sol.carFleet(target = 10, position = [1,4], speed = [3,2]))