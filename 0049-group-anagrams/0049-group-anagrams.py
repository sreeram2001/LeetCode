class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        freq = {}

        for s in strs:
            sort_s = "".join(sorted(s))

            if sort_s in freq:
                freq[sort_s].append(s)
            else:
                freq[sort_s] = [s]
        
        op = []
        for i in freq:
            op.append(freq[i])
        
        return op
        