class Solution:
    def wordBreakhelper(self, s: str, wordDict: List[str], memo) -> bool:
        if s in memo:
            return memo[s]
        condition = False
        for word in wordDict:
            if len(word) <= len(s) and word == s[0 : len(word)]:
               condition = condition or self.wordBreakhelper(s[len(word) : ], wordDict, memo)
        memo[s] = condition
        return memo[s]
        
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        return self.wordBreakhelper(s, wordDict, {"" : True})