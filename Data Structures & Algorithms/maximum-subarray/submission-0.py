class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr_sum = 0
        max_sum = nums[0]

        for i in range(len(nums)):
            current = nums[i]
            if current > 0:
                if curr_sum < 0:
                    curr_sum = current
                else:
                    curr_sum += current
            else:
                if curr_sum < 0:
                    curr_sum = current
                else:
                    curr_sum += current
            max_sum = max(max_sum, curr_sum)

        return max_sum
