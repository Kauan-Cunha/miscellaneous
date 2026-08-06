from typing import List

class Solution_hashMap:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        sumTable = dict()
        for i, n in enumerate(numbers):
            if n in sumTable:
                return [sumTable[i], i]
            else:
                sumTable[target - n] = i

class Solution_twoPointers:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0 
        j = len(numbers) - 1
        while numbers[i] + numbers[j] != target:
            if numbers[i] + numbers[j] < target:
                i += 1
            else:
                j += 1

        return [i, j]