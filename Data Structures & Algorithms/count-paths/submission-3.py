import math

class Solution:
    def finduniquePaths(self, m: int, n: int, memo) -> int:
        if (m, n) in memo:
            return memo[(m, n)]
        if m == 1 or n == 1:
            return 1
        else:
            memo[(m - 1, n)] = self.finduniquePaths(m - 1, n, memo)
            memo[(m, n - 1)] = self.finduniquePaths(m, n - 1, memo)
            return self.finduniquePaths(m - 1, n, memo) + self.finduniquePaths(m, n - 1, memo)
        
    def uniquePaths(self, m: int, n: int) -> int:
        return self.finduniquePaths(m , n, {})
        