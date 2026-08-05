from typing import List

#obvious one
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        count = 1
        max = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1] + 1:
                count += 1
            elif nums[i] != nums[i - 1]:
                max = count if count > max else max
                count = 1

        return max if max > count else count


sol = Solution()
print(sol.longestConsecutive(nums=[0,3,2,5,4,6,1,1]))