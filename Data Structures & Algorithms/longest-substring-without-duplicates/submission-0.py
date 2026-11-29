class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        elif len(s) == 1:
            return 1
        else:
            l = 0
            r = 1
            chars = set()
            chars.add(s[l])
            max_size = 0
            while r <= len(s) - 1:
                while s[r] in chars:
                    chars.remove(s[l])
                    l += 1
                chars.add(s[r])
                max_size = max(max_size, r - l + 1)
                r += 1
            return max_size

