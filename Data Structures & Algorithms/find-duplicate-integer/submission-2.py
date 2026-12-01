class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        fast = 0
        slow1 = 0
        fast = nums[nums[fast]]
        slow1 = nums[slow1]
        while slow1 != fast:
            fast = nums[nums[fast]]
            slow1 = nums[slow1]
        slow2 = 0
        while slow1 != slow2:
            slow2 = nums[slow2]
            slow1 = nums[slow1]
        return slow1
