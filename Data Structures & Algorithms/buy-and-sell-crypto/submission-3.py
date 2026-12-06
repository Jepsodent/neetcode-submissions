class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        currBuy = prices[0]

        for i in prices[1:]: 
            if i < currBuy: 
                currBuy = i
            currProfit = i - currBuy
            maxProfit = max(maxProfit, currProfit)    
        return maxProfit