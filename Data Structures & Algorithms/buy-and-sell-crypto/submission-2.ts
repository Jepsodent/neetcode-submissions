class Solution {
    /**
     * @param {number[]} prices
     * @return {number}
     */
    maxProfit(prices: number[]): number {
        let left = 0; 
        let right = 1; 
        let maxProfit = 0; 
        while(right < prices.length){
            if(prices[left] > prices[right]){
                left = right 
            }else{ 
                const profit = prices[right] - prices[left]
                if(profit > maxProfit){
                    maxProfit = profit
                }
            }
            right++
        }
        return maxProfit
    }
}
