class Solution:
    def trap(self, height: List[int]) -> int:
        l=0
        r=len(height)-1
        maxwater=0
        leftmax=height[l]
        rightmax=height[r]


        while l < r:
            if leftmax < rightmax:
                l=l+1
                leftmax = max(leftmax, height[l])
                maxwater = maxwater + leftmax-height[l]

            else:
                r=r-1
                rightmax = max(rightmax,height[r])
                maxwater=maxwater+rightmax-height[r]

        return maxwater
        