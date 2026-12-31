class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        minsoFar = prices[0]
        maxProf = 0

        for i in prices:
            maxProf = max(maxProf, i-minsoFar)
            minsoFar = min(minsoFar, i)
        
        return maxProf