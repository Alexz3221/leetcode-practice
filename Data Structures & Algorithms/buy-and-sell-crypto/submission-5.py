class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        buyPrice = 0
        sellPrice = 1
        while sellPrice < len(prices):
            if prices[buyPrice] < prices[sellPrice]:
                maxProfit = max(maxProfit, prices[sellPrice] - prices[buyPrice])
            else:
                buyPrice = sellPrice
            sellPrice = sellPrice + 1

        return maxProfit