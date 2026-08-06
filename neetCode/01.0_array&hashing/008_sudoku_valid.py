from typing import List
import collections

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxTable = {x : set() for x in range(9)}
        rowTable = {x : set() for x in range(9)}
        columnTable = {x : set() for x in range(9)}

        j  = 0
        while j < 9:
            i = 0
            while i < 9:
                curr = board[i][j]

                if curr != '.':
                    box_n = (i//3) + (j//3)*3
                    if curr in columnTable[i] or curr in rowTable[j] or curr in boxTable[box_n]:
                        return False

                    columnTable[i].add(curr)
                    rowTable[j].add(curr)
                    boxTable[box_n].add(curr)

                i += 1

            j += 1

        return True 


class Solution_clean:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxTable = collections.defaultdict(set)
        rowTable = collections.defaultdict(set)
        columnTable = collections.defaultdict(set)

        for j in range(9):
            for i in range(9):
                curr = board[i][j]
                if curr == '.': 
                    continue

                box_n = (i//3) + (j//3)*3
                if (curr in columnTable[i] 
                    or curr in rowTable[j] 
                    or curr in boxTable[box_n]):
                    return False

                columnTable[i].add(curr)
                rowTable[j].add(curr)
                boxTable[box_n].add(curr)

        return True 



sol = Solution_clean()
print(sol.isValidSudoku(board =
[["1","2",".",".","3",".",".",".","."],
 ["4",".",".","5",".",".",".",".","."],
 [".","9","8",".",".",".",".",".","3"],
 ["5",".",".",".","6",".",".",".","4"],
 [".",".",".","8",".","3",".",".","5"],
 ["7",".",".",".","2",".",".",".","6"],
 [".",".",".",".",".",".","2",".","."],
 [".",".",".","4","1","9",".",".","8"],
 [".",".",".",".","8",".",".","7","9"]]))