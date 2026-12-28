class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        #prefixsm arr
        prefix = [0]

        for i in range(len(nums)):
            prefix.append( nums[i] + prefix[i] )

        #countprefix
        freqPref = {}
        op = 0

        for i in prefix:
            bal = i - k
            op += freqPref.get(bal, 0)

            freqPref[i] = freqPref.get(i, 0) + 1

        return op