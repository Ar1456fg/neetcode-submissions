class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        elif n == 2:
            return 2
        else:
            results = [1,2]
            for i in range(n - 2):
                results.append(results[-1] + results[-2])
            return results[-1]