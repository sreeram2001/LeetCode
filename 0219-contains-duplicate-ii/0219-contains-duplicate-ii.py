class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        freq = {}

        for j in range(0, len(nums)):
            if nums[j] in freq:
                if j - freq[nums[j]] <= k:
                    return True
            
            freq[nums[j]] = j
        
        return False

        

