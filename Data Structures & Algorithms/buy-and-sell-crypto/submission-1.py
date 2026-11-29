class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_price_future = [prices[-1] for i in range(len(prices))]
        curr_max = prices[-1]
        for i in range(2, len(prices) + 1):
            max_price_future[-i] = curr_max
            curr_max = max(prices[-i], curr_max)
        max_profit = 0
        for i in range(len(prices)):
            max_profit = max(max_profit, max_price_future[i] - prices[i])
        return max_profit