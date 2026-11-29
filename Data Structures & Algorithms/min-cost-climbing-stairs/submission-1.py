class Solution:
    def minCostStair(self, cost, memo, i) -> int:
        if i in memo:
            return memo[i]
        if i <= 1:
            return 0
        else:
            result = min(cost[i - 2] + self.minCostStair(cost, memo, i - 2), cost[i - 1] + self.minCostStair(cost, memo, i - 1))
            memo[i] = result
            return result
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        return self.minCostStair(cost, {}, len(cost))