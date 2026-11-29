class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        out = list(count.keys())
        out.sort(key=lambda x: count[x])
        return out[len(out) - k:]