class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        postfix = [1]
        output = []
        for i in range(len(nums) - 1, 0, -1):
            postfix.append(postfix[-1] * nums[i])
        postfix.reverse()
        for i in range(len(nums) - 1):
            prefix.append(prefix[-1] * nums[i])
        for i in range(len(nums)):
            output.append(prefix[i] * postfix[i])
        return output


