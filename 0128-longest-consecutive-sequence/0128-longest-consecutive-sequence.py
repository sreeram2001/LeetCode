class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        myset = set(nums)
        maxStreak = 0

        for m in myset:
            #check if streak starts from here, no previous element before ths
            if (m-1) not in myset:
                streak = 1
                currNum = m

                #loop until consecutive
                while (currNum+1) in myset:
                    currNum += 1
                    streak += 1

                maxStreak = max(maxStreak, streak)

        return maxStreak

    
        
        

        