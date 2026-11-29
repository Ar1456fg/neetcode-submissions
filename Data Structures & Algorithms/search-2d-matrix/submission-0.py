class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        left = 0
        right = len(nums) - 1
        while (left <= right):
            mid = (left + right) // 2
            if (target == nums[mid]):
                return True
            elif (target < nums[mid]):
                right = mid - 1
            else:
                left = mid + 1
        return False
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix) - 1
        while (left <= right):
            mid = (left + right) // 2
            if (target > matrix[mid][-1]):
                left = mid + 1
            elif (target < matrix[mid][0]):
                right = mid - 1
            else:
                return self.search(matrix[mid], target)
        return False