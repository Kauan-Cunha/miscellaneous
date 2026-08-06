from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash = set()
        for i in nums:
            try:
                hash.remove(i)
                return True
            except KeyError:
                hash.add(i)

        return False