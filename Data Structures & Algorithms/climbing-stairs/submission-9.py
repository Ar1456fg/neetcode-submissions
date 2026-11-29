class Solution:    
    def climbStairs(self, n: int) -> int:
        results = [1, 2]
        if n == 1:
            return results[0]
        if n == 2:
            return results[1]
        for i in range(n - 2):
            results.append(results[-1] + results[-2])
        return results[-1]