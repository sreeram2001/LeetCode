class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:

        window = 0
        maxSum = 0

        for i in range(k):
            window += nums[i]
        
        maxSum = window
        
        for i in range(k, len(nums)):
            window = window - nums[i-k] + nums[i]
            maxSum = max(maxSum, window)

        return maxSum/k
        