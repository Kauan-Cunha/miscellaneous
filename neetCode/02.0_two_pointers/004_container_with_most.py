from typing import List

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # (j - i) * min(height[i], height[j]) = area
        i, j = 0, len(heights) - 1
        res = 0
        while i < j:
            curr_area = (j - i) * min(heights[i], heights[j])
            res = max(curr_area, res)

            if heights[i] > heights[j]:
                j -= 1
            else:
                i += 1

        return res

sol = Solution()
sol.maxArea()