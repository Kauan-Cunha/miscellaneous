from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anaTable = dict() 

        for str in strs:
            anagram = [0]*24
            for l in str:
                anagram[ord(l) - ord('a')] += 1
            
            h_anagram = tuple(anagram)
            if anaTable.get(h_anagram): 
                anaTable[h_anagram].append(str)
            else:
                anaTable[h_anagram] = [str]

        result = [x for _, x in anaTable.items()]

        return result



sol = Solution()
print(sol.groupAnagrams(strs = ["act","pots","tops","cat","stop","hat"]))