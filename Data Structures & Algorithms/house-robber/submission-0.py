class Solution:
    
    def robStart(self, nums: List[int], start_index, memo):
        if start_index in memo:
            return memo[start_index]
        if start_index == len(nums) - 1:
            return nums[-1]
        if start_index >= len(nums):
            return 0
        result = max(nums[start_index] + self.robStart(nums, start_index + 2, memo), nums[start_index + 1] + self.robStart(nums, start_index + 3, memo))
        memo[start_index] = result
        return result
    
    def rob(self, nums: List[int]) -> int:
        return self.robStart(nums, 0, {})
        