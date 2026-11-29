class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        minp = 1
        maxp = 1
        globalmax = nums[0]
        for num in nums:
            temp = maxp
            maxp = max(minp * num, maxp * num, num)
            globalmax = max(globalmax, maxp)
            minp = min(minp * num, temp * num, num)
        return globalmax