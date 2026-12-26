class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        op = []

        for i in nums:
            freq[i] = freq.get(i, 0) + 1

        sortFreq = dict(sorted (freq.items(), key=lambda item : item[1], reverse = True) )
        
        for i in sortFreq:
            op.append(i)
            k -= 1
            
            if k == 0:
                break

        return op


        
        