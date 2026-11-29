class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapping = {}
        for i in range(len(nums)):
            num = target - nums[i]
            if mapping.get(num, None) == None:
                mapping[nums[i]] = i
            else:
                return [mapping[num], i]
        
        