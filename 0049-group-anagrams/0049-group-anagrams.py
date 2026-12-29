class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        groups = defaultdict(list)

        for s in strs:
            counter = [0]*26

            for char in s:
                counter[ord(char) - ord("a")] += 1
            
            groups[ tuple(counter) ].append(s)
        
        return list(groups.values())