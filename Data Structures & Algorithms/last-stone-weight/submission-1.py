import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        negatedstones = []
        for stone in stones:
            negatedstones.append(-stone)
        heapq.heapify(negatedstones)
        while len(negatedstones) > 1:
            x = heapq.heappop(negatedstones)
            y = heapq.heappop(negatedstones)
            heapq.heappush(negatedstones, x - y)
        if len(negatedstones) == 1:
            return -negatedstones[0]
        else:
            return 0

            