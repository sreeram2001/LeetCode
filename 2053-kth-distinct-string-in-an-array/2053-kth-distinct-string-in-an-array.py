class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        
        dictt = {}
        for i in arr:
            dictt[i] = dictt.get(i, 0) + 1
        
        for i in dictt:
            if dictt[i] == 1:
                k -= 1
            
            if k == 0:
                return i

        return ""
        