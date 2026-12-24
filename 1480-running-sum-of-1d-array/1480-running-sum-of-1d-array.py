class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        
        sumi = nums[0]

        for i in range(1, len(nums)):
            sumi += nums[i]
            nums[i] = sumi

        return nums

            
        