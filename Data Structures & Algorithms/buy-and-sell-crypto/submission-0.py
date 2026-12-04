class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = [0]*len(prices)
        print(profit)
        for i, n in enumerate(prices[:-1]):
            profit[i] = max(prices[i+1:]) - n
            print(profit[i])

        # profit.append(0) # last element is already set to 0 that never updates.
        return(max(profit))