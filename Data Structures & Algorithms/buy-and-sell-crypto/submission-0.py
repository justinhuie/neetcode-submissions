class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        maxPrice = 0
        for r in range(1, len(prices)):
            maxPrice = max(maxPrice, prices[r] - prices[l])
            if prices[r] < prices[l]:
                l = r
        return maxPrice
        # max price = 0
        # [10, 1, 5, 6, 7 ,1]
        # []


        
    
            

        