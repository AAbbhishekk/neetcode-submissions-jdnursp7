class Solution:
    def trap(self, height: List[int]) -> int:

        if not height:
            return 0

        l=0
        r=len(height)-1
        water = 0

        maxleft = height[l]
        maxright= height[r]

        while l <r:
            if maxleft < maxright:
                l=l+1
                maxleft = max(maxleft, height[l])
                water = water + maxleft - height[l]

            else:
                r=r-1
                maxright=max(maxright,height[r])
                water = water + maxright - height[r]

        return water
        