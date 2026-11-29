class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        if n <= 1:
            return 0
        results = [0 ,0]
        for i in range(2, n + 1):
            results.append(min(results[i-1] + cost[i - 1], results[i-2] + cost[i - 2]))
        return results[-1]
        