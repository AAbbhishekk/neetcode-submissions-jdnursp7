class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        left_prod=[]
        right_prod=[]
        curProd=1
        for i in range(len(nums)):
            curProd = nums[i]*curProd
            left_prod.append(curProd)
        # print(left_prod)

        curProd=1
        for i in range(len(nums)):
            curProd = nums[-i-1]*curProd
            right_prod.append(curProd)
        # print(right_prod)

        result = []

        for i in range(len(nums)):
            left = left_prod[i-1] if i>0 else 1
            right = right_prod[len(nums)-i-2] if i<len(nums)-1 else 1
            result.append(left*right)

        return result

