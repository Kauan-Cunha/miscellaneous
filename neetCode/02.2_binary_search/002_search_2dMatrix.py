from typing import List
import bisect

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #finding row (log m)
        
        #i need to revisit it later, to find out the proper way of doing it first try.
        u, d= len(matrix) - 1, 0
        while d <= u:
            mid = d + (u - d) // 2
            if matrix[mid][0] > target:
                u = mid - 1
            elif matrix[mid][0] < target:
                d = mid + 1
            else:
                return True
        
        #Now, finding the column (log n)
        l, r = 0, len(matrix[0]) - 1
        d = d - 1 if d >= len(matrix) or  matrix[d][0] > target else d
        while l <= r:
            mid = l + (r - l) // 2
            if matrix[d][mid] > target:
                r = mid - 1
            elif matrix[d][mid] < target:
                l = mid + 1
            else:
                return True
        #log m + log n = log(m*n)
        return False

class Solution_built_in:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])

        ip = bisect.bisect_left(matrix, target, key = lambda x: x[0])
        if ip <= m - 1 and matrix[ip][0] == target: 
            return True

        ip2 = bisect.bisect_left(matrix[ip - 1], target)
        if ip2 >= n or  matrix[ip - 1][ip2] != target: 
            return False

        return True
    
    
sol = Solution_built_in()
print(sol.searchMatrix(matrix=[[1], [3]], target=3))
print(sol.searchMatrix(matrix=[[1,3,5,7],[10,11,16,20],[23,30,34,60]], target=4))
print(sol.searchMatrix(matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40], [43,44,45,47]], target = 12))
        