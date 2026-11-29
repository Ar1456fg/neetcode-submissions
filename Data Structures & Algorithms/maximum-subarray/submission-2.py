class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr_sum = 0
        max_sum = nums[0]

        for i in range(len(nums)):
            current = nums[i]
            curr_sum = max(current, curr_sum + current)
            max_sum = max(max_sum, curr_sum)

        return max_sum
