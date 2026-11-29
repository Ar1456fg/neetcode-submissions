class Solution:
    def coinChangehelper(self, coins: List[int], amount: int, memo) -> int:
        if amount in memo:
            return memo[amount]
        temp = []
        for coin in coins:
            if coin <= amount and self.coinChangehelper(coins, amount - coin, memo) != -1:
                temp.append(self.coinChangehelper(coins, amount - coin, memo) + 1)
        if temp:
            memo[amount] = min(temp)
        else:
            memo[amount] = -1
        return memo[amount]
        
    def coinChange(self, coins: List[int], amount: int) -> int:
        return self.coinChangehelper(coins, amount, {0 : 0})