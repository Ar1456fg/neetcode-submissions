class Solution:
    def countSubstrings(self, s: str) -> int:
        total = 0
        for i in range(len(s)):
            l = i
            r = i
            count_i = 1
            while l > 0 and r < len(s) - 1 and s[l - 1] == s[r + 1]:
                l -= 1
                r += 1
                count_i += 1
            total += count_i
        for i in range(len(s) - 1):
            l = i
            r = i + 1
            if s[l] == s[r]:
                count_i = 1
                while l > 0 and r < len(s) - 1 and s[l - 1] == s[r + 1]:
                    l -= 1
                    r += 1
                    count_i += 1
            else:
                count_i = 0
            total += count_i
        return total
