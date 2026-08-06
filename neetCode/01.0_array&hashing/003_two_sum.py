from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sumTable = dict()
        
        for i, num in enumerate(nums):
            remain =  target - num
            if sumTable.get(remain):
                return [sumTable[remain][0], i]

            if sumTable.get(num):
                sumTable[num].add(i)
            else:
                print('aqui')
                sumTable[num] = [i]


sol = Solution()
print(sol.twoSum(nums=[0,4,3,0], target=0))