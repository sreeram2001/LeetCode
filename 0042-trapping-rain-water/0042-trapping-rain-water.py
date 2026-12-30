class Solution:
    def trap(self, height: List[int]) -> int:

        leftMax = [0]
        rightMax = [0]*len(height)

        for i in range(1,len(height)):
            leftMax.append( max(leftMax[i-1],height[i-1]) )
        
        for j in range(len(height)-2, -1, -1):
            rightMax[j] = max(rightMax[j+1], height[j+1])
        
        totalCap = 0
        for i in range(len(height)):
            totalCap += max(0, min(rightMax[i], leftMax[i]) - height[i])

        return totalCap 


            
        