class Solution:
    def climbStairWays(self, n: int, memo) -> int:
        if n in memo:
            return memo[n]
        if n == 1:
            return 1
        elif n == 2:
            return 2
        memo[n] = self.climbStairWays(n - 1, memo) + self.climbStairWays(n - 2, memo)
        return memo[n]
        
    def climbStairs(self, n: int) -> int:
        return self.climbStairWays(n, {})