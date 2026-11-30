class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = 999
        max_prof = 0 
        for price in prices: 
            if min_price > price: 
                min_price = price 
            if (price - min_price) > max_prof: 
                max_prof = price - min_price 
        return max_prof 
        