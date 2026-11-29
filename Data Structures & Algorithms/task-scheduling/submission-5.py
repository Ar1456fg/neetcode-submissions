from collections import deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = {}
        heap = []
        time = 0
        q = deque()

        for task in tasks:
            freq[task] = freq.get(task, 0) + 1
        for task in freq.keys():
            heap.append((-freq[task], task))
        heapq.heapify(heap)

        while len(heap) != 0 or len(q) != 0:
            if len(q) == 0:
               neg_frequency, task_to_do = heapq.heappop(heap)
               frequency = -neg_frequency
               if frequency - 1 > 0:
                    q.append((frequency - 1, task_to_do, time + n + 1))
            else:
                frequency, task, t = q[0]
                if t == time:
                    if frequency > 0:
                        heapq.heappush(heap, (-frequency, task))
                    q.popleft()
                if len(heap) != 0:
                    neg_frequency, task_to_do = heapq.heappop(heap)
                    frequency = -neg_frequency
                    if frequency - 1 > 0:
                        q.append((frequency - 1, task_to_do, time + n + 1))
            time += 1
        return time