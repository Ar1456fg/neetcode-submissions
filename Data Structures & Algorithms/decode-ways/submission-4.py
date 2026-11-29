class Solution:
    def numDecodingshelper(self, s: str, i: int, memo) -> int:
        encoding = {str(i): chr(64 + i) for i in range(1, 27)}
        if i in memo:
            return memo[i]
        if s[0] == "0":
            memo[i] = 0
            return 0
        if len(s) == 1:
            memo[i] = 1
            return 1
        if s[0 : 2] not in encoding:
            memo[i] = self.numDecodingshelper(s[1:], i + 1, memo) 
            return memo[i]
        else:
            if len(s) == 2:
                memo[i] = 1 + self.numDecodingshelper(s[1:], i + 1, memo)
                return memo[i]
            else:
                memo[i] = self.numDecodingshelper(s[1:], i+1, memo) + self.numDecodingshelper(s[2:], i+2, memo)
                return memo[i]

    def numDecodings(self, s: str) -> int:
        return self.numDecodingshelper(s, 0, {})
