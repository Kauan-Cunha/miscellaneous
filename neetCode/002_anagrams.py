class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        table = dict()
        #counts the letters in s
        for l in s:
            table[l] = 1 if table.get(l) is None else table[l] + 1

        #count the l letters backwards
        for l in t:
            if table.get(l) is None:
                return False
            table[l] -= 1

        #check if the counting was the same
        for key, value in table.items():
            if value != 0:
                return False

        return True
