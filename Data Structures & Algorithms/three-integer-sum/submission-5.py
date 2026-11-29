class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sols = []
        asc = sorted(nums)
        for i in range(len(asc) - 2):
            if i > 0 and asc[i] == asc[i - 1]:
                continue
            target = -asc[i]
            left = i + 1
            right = len(asc) - 1
            while left < right:
                curr_sum = asc[left] + asc[right]
                if curr_sum == target:
                    sols.append([asc[i], asc[left], asc[right]])
                    left += 1
                    right -= 1
                    while left < right and asc[left - 1] == asc[left]:
                        left += 1
                    while left < right and asc[right + 1] == asc[right]:
                        right -= 1
                elif curr_sum > target:
                    right -= 1
                    while left < right and asc[right + 1] == asc[right]:
                        right -= 1
                else: 
                    left += 1
                    while left < right and asc[left - 1] == asc[left]:
                        left += 1

        return sols
        