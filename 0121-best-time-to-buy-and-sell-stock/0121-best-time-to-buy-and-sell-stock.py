class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        leastPrice = prices[0]
        maxProfit = 0
        for price in range(1,len(prices)):
            leastPrice = min(leastPrice,prices[price])
            currProfit = prices[price]-leastPrice
            maxProfit = max(currProfit,maxProfit)
        return maxProfit

