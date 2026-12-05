class Solution:
    def getAverages(self, nums: list[int], k: int) -> list[int]:
        ans=[-1] * len(nums)
        
        sum1=0
        if 2*k+1 > len(nums):
            return ans
        for i in range(2*k+1):
            sum1+=nums[i]
        i=k
        low=i-k
        high=i+k
        while low>=0 and high<len(nums):
            
            ans[i]=sum1//(2*k+1)
            sum1-=nums[low]
            low+=1
            high+=1
            if high<len(nums):
                sum1+=nums[high]
            i+=1
        return ans


            