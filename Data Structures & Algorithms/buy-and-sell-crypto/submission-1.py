class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        print(profit)
        for i, n in enumerate(prices[:-1]):
            potentialProfit = max(prices[i+1:]) - n
            if potentialProfit > profit:
                profit = potentialProfit

        # profit.append(0) # last element is already set to 0 that never updates.
        return(profit)