from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res, k = set(), 0
        nums.sort()

        while k <= len(nums) - 3:
            #faz o two sum com o resto
            i = k + 1
            j = len(nums) - 1
            while i < j:
                curr_sum = nums[k] + nums[i] + nums[j]

                if curr_sum == 0:
                    res.add((nums[k], nums[i], nums[j]))
                    i += 1
                elif curr_sum < 0:
                    i += 1
                else:
                    j -= 1

            k += 1

        return [list(x) for x in res]

sol = Solution()
print(sol.threeSum(nums=[-2,0,1,1,2]))