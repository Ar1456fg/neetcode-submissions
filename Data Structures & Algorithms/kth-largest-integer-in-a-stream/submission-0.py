import heapq

class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.pq = nums
        heapq.heapify(self.pq)
        self.k = k

    def add(self, val: int) -> int:
        heapq.heappush(self.pq, val)
        for i in range(len(self.pq) - self.k):
            heapq.heappop(self.pq)
        return self.pq[0]
