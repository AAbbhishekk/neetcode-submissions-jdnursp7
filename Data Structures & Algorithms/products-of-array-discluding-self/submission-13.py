class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        left_prod=[]
        right_prod=[]
        curProd=1
        for i in range(len(nums)):
            
            left_prod.append(curProd)
            curProd = nums[i]*curProd
        # print(left_prod)

        curProd=1
        for i in range(len(nums)-1,-1,-1):
            
            right_prod.append(curProd)
            curProd = nums[i]*curProd
        

        result = []
        for i in range(len(nums)):
            result.append(left_prod[i]*right_prod[-i-1])

        return result
