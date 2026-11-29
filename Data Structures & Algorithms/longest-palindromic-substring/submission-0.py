class Solution:
    def longestPalindrome(self, s: str) -> str:
        longestSubstring = 1
        out = ""
        for i in range(len(s)):
            l = i
            r = i
            while r + 1 < len(s) and l - 1 >= 0 and s[r + 1] == s[l - 1]:
                l -= 1
                r += 1
            if r - l + 1 >= len(out):
                out = s[l : r + 1]
        for i in range(len(s) - 1):
            l = i
            r = i + 1
            if s[l] != s[r]:
                continue
            while r + 1 < len(s) and l - 1 >= 0 and s[r + 1] == s[l - 1]:
                l -= 1
                r += 1
            if r - l + 1 >= len(out):
                out = s[l : r + 1]
        return out