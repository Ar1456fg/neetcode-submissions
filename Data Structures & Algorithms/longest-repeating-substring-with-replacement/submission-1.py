class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        l = 0
        r = 0
        max_substring = 0
        max_freq = 0

        for r in range(len(s)):
            freq[s[r]] = freq.get(s[r], 0) + 1

            while k < (r - l + 1) - max(freq.values()):
                freq[s[l]] -= 1
                l += 1
            
            max_substring = max(r - l + 1, max_substring)

        return max_substring


