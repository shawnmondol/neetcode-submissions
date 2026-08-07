class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy_price, sell_price, profit = prices[0], prices[0], 0

        for r in range(1, len(prices)):
            profit = max(profit, prices[r] - buy_price)
            
            if prices[r] < buy_price:
                buy_price = prices[r]
        
        return profit