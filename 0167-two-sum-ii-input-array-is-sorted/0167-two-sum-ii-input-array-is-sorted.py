class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers)-1

        op = []

        while l < r:
            if numbers[l] + numbers[r] == target:
                op.append(l+1)
                op.append(r+1)
                return op
            elif numbers[l] + numbers[r] > target:
                r -= 1
            else:
                l += 1
        
        return op
