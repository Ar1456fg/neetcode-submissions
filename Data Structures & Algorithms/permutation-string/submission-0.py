class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        freq = {}
        for char in s1:
            freq[char] = freq.get(char, 0) + 1
        left = 0
        curr_freq = {}
        for i in range(len(s1)):
            curr_freq[s2[i]] = curr_freq.get(s2[i], 0) + 1
        if curr_freq == freq:
            return True
        for right in range(len(s1), len(s2)):
            curr_freq[s2[left]] -= 1
            if curr_freq[s2[left]] == 0:
                del curr_freq[s2[left]]
            left += 1
            curr_freq[s2[right]] = curr_freq.get(s2[right], 0) + 1
            if curr_freq == freq:
                return True

        return False