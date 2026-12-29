class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        
        countfreq = {0:-1}
        sumi = 0

        for i in range(len(nums)):
            sumi += nums[i]
            rem = sumi%k

            if rem in countfreq:
                if i - countfreq[rem] >= 2:
                    return True
            else:
                countfreq[rem] = i

        return False

