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
        left1 = minindex
        right1 = len(nums) - 1
        while left1 <= right1:
            mid = (left1 + right1) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right1 = mid - 1
            else:
                left1 = mid + 1
        left2 = 0
        right2 = minindex - 1
        while left2 <= right2:
            mid = (left2 + right2) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right2 = mid - 1
            else:
                left2 = mid + 1
        return -1