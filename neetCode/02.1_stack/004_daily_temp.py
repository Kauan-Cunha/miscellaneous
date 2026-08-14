from typing import List

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            if not len(stack) or temp < stack[-1][0]:
                stack.append((temp, i))
            else:
                while len(stack) and stack[-1][0] < temp:
                    _, index = stack.pop()
                    res[index] = i - index

                stack.append((temp, i))

        return res
                

sol = Solution()
print(sol.dailyTemperatures(temperatures = [30,38,30,36,35,40,28]))