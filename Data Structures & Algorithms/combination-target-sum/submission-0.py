class Solution:
    def combination(self, nums, target, index):
        sums = []
        for i in range(index, len(nums)):
            if target == nums[i]:
                sums.append([nums[i]])
            if target > nums[i]:
                for cs in self.combination(nums, target - nums[i], i):
                    cs.append(nums[i])
                    sums.append(cs)
        return sums

    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        return self.combination(nums, target, 0)
            