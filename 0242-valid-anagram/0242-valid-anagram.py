class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False
        
        freqS = {}
        for i in s:
            freqS[i] = freqS.get(i, 0) + 1

        for j in t:
            freq = freqS.get(j, 0)
            if freq == 0:
                return False
            freqS[j] -= 1

        return True