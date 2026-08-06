from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countTable = dict()
        for num in nums:
            if countTable.get(num):
                countTable[num] += 1
            else:
                countTable[num] = 1

        ordenado = sorted(countTable.items(), key=lambda x: x[1], reverse=True)
        return [x[0] for x in ordenado[0:k]]

class Solution2:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countBucket = [[] for _ in range(len(nums))]
        countTable = dict()

        #conta
        for num in nums:
            countTable[num] = 1 + countTable.get(num, 0)

        #monta o bucket
        for num, qtd in countTable.items():
            countBucket[qtd - 1].append(num)

        #agora é linear
        result = []
        for b in reversed(countBucket):
            if k <= 0:
                return result
            if b:
                while len(b) > 0:
                    result.append(b.pop())
                    k -= 1

        return result