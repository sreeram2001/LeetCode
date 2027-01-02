class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        dictt = {}
        maxWindow = 0
        l = 0
        r = 0

        while r < len(s):
            if s[r] not in dictt:
                dictt[s[r]] = r
                r += 1
            else:
                while s[r] in dictt:
                    dictt.pop(s[l])
                    l += 1
                    
            maxWindow = max(maxWindow, r-l)
        
        return maxWindow


        