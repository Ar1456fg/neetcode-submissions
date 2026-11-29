class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = set()
        for value in nums:
            s.add(value)
        return (len(s) != len(nums))


