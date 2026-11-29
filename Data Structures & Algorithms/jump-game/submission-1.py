class Solution:
    def canJumpTo(self, nums: List[int], index) -> bool:
        if index == 0:
            return True
        for i in range(index - 1, -1, -1):
            if nums[i] + i >= index:
                return self.canJumpTo(nums, i)
        return False

    def canJump(self, nums: List[int]) -> bool:
        return self.canJumpTo(nums, len(nums) - 1)