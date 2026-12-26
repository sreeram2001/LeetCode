class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        
        arr = [-1 for i in range(100)]

        for i in bulbs:
            arr[i-1] = -1*arr[i-1]

        op = []
        for i in range(len(arr)):
            if arr[i] == 1:
                op.append(i+1)

        return op

        
