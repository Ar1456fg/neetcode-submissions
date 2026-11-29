class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        maxLength = 0
        for num in nums:
            counter = 1
            if num - 1 not in num_set:
                k = num + 1
                while k in num_set:
                    counter += 1
                    k += 1
                maxLength = max(maxLength, counter)
        return maxLength