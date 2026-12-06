class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:
        nums.sort()
        prefix=[0] * len(nums)
        prefix[0]=nums[0]
        for i in range(1,len(nums)):
            prefix[i]=prefix[i-1]+nums[i]
        low=0
        high=0
        ans=1
        while high<len(nums):
            windowsize=high-low+1
            windowsum=windowsize*nums[high]
            originalsum=prefix[high]-prefix[low]+nums[low]
            operations=windowsum-originalsum
            while operations>k:
                low+=1
                windowsize=high-low+1
                windowsum=windowsize*nums[high]
                originalsum=prefix[high]-prefix[low]+nums[low]
                operations=windowsum-originalsum
            ans=max(ans,high-low+1)
            high+=1
        return ans

                


                
