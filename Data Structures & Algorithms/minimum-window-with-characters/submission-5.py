class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_freq = {}
        for ch in t:
            t_freq[ch] = t_freq.get(ch, 0) + 1
        left = 0
        right = 0
        curr_freq = {}
        shortest_valid_window_size = len(s)
        shortest_valid_window = ""
        formed = 0
        while right < len(s) and right >= left:
            curr_freq[s[right]] = curr_freq.get(s[right], 0) + 1
            if s[right] in t_freq and t_freq[s[right]] == curr_freq[s[right]]:
                formed += 1
            while formed == len(t_freq):
                if shortest_valid_window_size >= right - left + 1:
                    shortest_valid_window_size = right - left + 1
                    shortest_valid_window = s[left : right + 1]
                curr_freq[s[left]] -= 1
                if s[left] in t_freq and t_freq[s[left]] > curr_freq[s[left]]:
                    formed -= 1
                left += 1
            right += 1
        return shortest_valid_window