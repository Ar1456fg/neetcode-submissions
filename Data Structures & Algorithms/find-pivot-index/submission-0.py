class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix = [0]
        for i in range(len(nums)):
            prefix.append(prefix[i] + nums[i])
        for i in range(len(nums)):
            rightsum = prefix[-1] - prefix[i + 1]
            leftsum = prefix[i]
            if (leftsum == rightsum):
                return i
        return -1
        