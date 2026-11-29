class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        seen = set()
        for i in range(len(nums)):
            left = i + 1
            right = len(nums) - 1
            nums_sorted = sorted(nums)
            target = -nums_sorted[i]
            while left < right:
                currentSum = nums_sorted[left] + nums_sorted[right]
                if currentSum < target:
                    left += 1
                elif currentSum > target:
                    right -= 1
                else:
                    seen.add((nums_sorted[i], nums_sorted[left], nums_sorted[right]))
                    left += 1
                    right -= 1
        return [list(t) for t in seen]
