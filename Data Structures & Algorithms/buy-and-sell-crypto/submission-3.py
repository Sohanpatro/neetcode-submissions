class Solution:
    
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        lowestPrice = prices[0]

        for sellingPrice in prices:
            maxP = max(maxP, sellingPrice - lowestPrice)
            lowestPrice = min(lowestPrice, sellingPrice)
        return maxP