class Solution:
    def findCut(self, nums) -> int:
        l = 0
        r = len(nums) - 1
        while l < r:
            mid = (l + r) // 2
            if nums[mid] < nums[l]:
                r = mid
                l += 1
            elif nums[mid] > nums[r]:
                l = mid + 1
            else:
                return l
        return l
    def search(self, nums: List[int], target: int) -> int:
        minindex = self.findCut(nums)
        if target <= nums[-1]:
            left1 = minindex
            right1 = len(nums) - 1
        else:
            left1 = 0
            right1 = minindex - 1

        while left1 <= right1:
            mid = (left1 + right1) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right1 = mid - 1
            else:
                left1 = mid + 1

        return -1