import heapq
import math


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        negatedds = []
        heapq.heapify(negatedds)

        for [x, y] in points:
            d = math.sqrt(x ** 2 + y ** 2)
            heapq.heappush(negatedds, (-d, x, y))

            if len(negatedds) > k:
                heapq.heappop(negatedds)

                
        return [[x,y] for (_, x, y) in negatedds]