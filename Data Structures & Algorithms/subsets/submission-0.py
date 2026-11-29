class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        if (nums == []):
            return [[]]
        item = nums[0]
        temp = []
        for element in self.subsets(nums[1:]):
            temp.append([item] + element)
        return self.subsets(nums[1:]) + temp
            