class Solution:
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        minkpos=-1
        maxkpos=-1
        ci=-1
        ans=0
        for i in range(len(nums)):
            if nums[i]==minK:
                minkpos=i
            if nums[i]==maxK:
                maxkpos=i
            if nums[i]>maxK or nums[i]<minK:
                ci=i
            temp=min(minkpos,maxkpos)-ci
            if temp<=0:
                ans+=0
            else:
                ans+=temp
        return ans