class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        max_water = 0
        while i < j:
            max_water = max((j - i) * min(heights[i], heights[j]), max_water) 
            if heights[i] > heights[j]:
                j -= 1
            elif heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
                i += 1
        return max_water
            