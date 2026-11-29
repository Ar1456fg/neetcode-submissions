class Solution:
    def trap(self, height: List[int]) -> int:
        total_water = 0
        l = 0
        r = len(height) - 1
        leftmax = height[l]
        rightmax = height[r]
        while l < r:
            if height[l] < height[r]:
                l += 1
                if height[l] < leftmax:
                    total_water += min(leftmax, rightmax) - height[l]
                else:
                    leftmax = height[l]
            elif height[l] > height[r]:
                r -= 1
                if height[r] < rightmax:
                    total_water += min(leftmax, rightmax) - height[r]
                else:
                    rightmax = height[r]
            else:
                l += 1
                if height[l] < leftmax:
                    total_water += min(leftmax, rightmax) - height[l]
                else:
                    leftmax = height[l]

        return total_water
