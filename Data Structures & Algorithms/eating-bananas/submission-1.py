class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lowerRate = 1
        UpperRate = piles[0]
        for pile in piles:
            if pile > UpperRate:
                UpperRate = pile
        while lowerRate <= UpperRate:
            mid = (lowerRate + UpperRate) // 2
            hours = 0
            for i in piles:
                hours += ((i + mid - 1) // mid)
            if hours > h:
                lowerRate = mid + 1
            elif hours <= h:
                k = mid
                UpperRate = mid - 1

        return k
        