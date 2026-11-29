class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixproduct = nums.copy()
        prefixproduct[0] = 1
        postfixproduct = nums.copy()
        postfixproduct[-1] = 1
        out = []
        for i in range(1, len(prefixproduct)):
            prefixproduct[i] = nums[i - 1] * prefixproduct[i - 1]
            postfixproduct[-1 - i] = nums[-i] * postfixproduct[-i]
        for i in range(len(nums)):
            out.append(prefixproduct[i] * postfixproduct[i])
        return out