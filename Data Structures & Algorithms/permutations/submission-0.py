class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        out = []
        temp = nums.copy()
        if (len(nums) == 1):
            out.append(nums)
            return out
        for element in nums:
            temp.remove(element)
            for permutation in self.permute(temp):
                out.append([element] + permutation)
            temp = nums.copy()
        return out
