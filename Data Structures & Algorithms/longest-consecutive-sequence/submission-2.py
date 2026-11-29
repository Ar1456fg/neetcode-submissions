class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        length = 0
        for i in range(len(nums)):
            counter = 0
            if nums[i] - 1 not in nums_set:
                current = nums[i] + 1
                counter += 1
                while current in nums_set:
                    counter += 1
                    current += 1
                if counter > length:
                    length = counter

        return length
                
                