class Solution:
    def jumpTo(self, nums: List[int], pos: int, memo) -> int:
        if pos in memo:
            return memo[pos]
        results = []
        for i in range(pos - 1, -1, -1):
            if nums[i] + i >= pos:
                results.append(1 + self.jumpTo(nums, i, memo))
        memo[pos] = min(results)
        return memo[pos]
                  
    def jump(self, nums: List[int]) -> int:
        return self.jumpTo(nums, len(nums) - 1, {0 : 0})