from typing import List

class Solution_Naive:

    def encode(self, strs: List[str]) -> str:
        return '#'.join(strs) if len(strs) > 0 else []
        
    def decode(self, s: str) -> List[str]:
        result = list(s.split(';.')) 
        return result if len(result) > 0 else ['']


class Solution:
    def encode(self, strs: List[str]) -> str:
        result = ''
        for s in strs:
            result += str(len(s)) + '#' + s

        return result
        
    def decode(self, s: str) -> List[str]:
        result, i = [], 0
        while i < len(s):
            j = i
            #pega o intevalo do len int
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            result.append(s[j + 1: j + 1 + length])
            i = j + 1 + length

        return result

sol = Solution()
result = sol.encode(strs=["Hello","World"])
print(sol.decode(result))