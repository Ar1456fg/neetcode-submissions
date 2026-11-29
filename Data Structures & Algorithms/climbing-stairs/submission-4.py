class Solution:
    def climbStairs(self, n: int) -> int:
        term_1 = 1
        term_2 = 2
        if (n == 1):
            return term_1
            
        for i in range(n - 2):
            temp = term_2
            term_2 += term_1
            term_1 = temp
        return term_2
            