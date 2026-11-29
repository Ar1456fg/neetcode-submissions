class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        left_boundaries = [0 for i in range(len(heights))]
        right_boundaries = [len(heights) - 1 for i in range(len(heights))]
        waiting_left = [len(heights) - 1]
        waiting_right = [0]
        i = 1
        while waiting_right[-1] != len(heights) - 1:
            while waiting_right and heights[i] < heights[waiting_right[-1]]:
                right_boundaries[waiting_right[-1]] = i - 1
                waiting_right.pop()
            waiting_right.append(i)
            i += 1
        i = len(heights) - 2
        while waiting_left[-1] != 0:
            while waiting_left and heights[i] < heights[waiting_left[-1]]:
                left_boundaries[waiting_left[-1]] = i + 1
                waiting_left.pop()
            waiting_left.append(i)
            i -= 1
        max_area = 0
        for i in range(len(heights)):
            max_area = max(heights[i] * (right_boundaries[i] - left_boundaries[i] + 1), max_area)
        return max_area


            
