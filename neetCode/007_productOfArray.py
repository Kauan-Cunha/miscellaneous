from typing import List

class Solution_simple:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        r_mult = [1] * len(nums)
        j = 1
        while j < len(nums):
            r_mult[j] = nums[j - 1] * r_mult[j - 1]
            j += 1

        l_mult = [1] * len(nums)
        j = len(nums) - 2
        while j >= 0:
            l_mult[j] = nums[j + 1] * l_mult[j + 1]
            j -= 1

        #juntas ambas os vetores
        res, i = [], 0
        while i < len(nums):
            res.append(r_mult[i] * l_mult[i])
            i += 1

        return res
        

sol = Solution_simple()
print(sol.productExceptSelf([1, 2, 3]))