class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:
        nums.sort()
        prefix=[0] * len(nums)
        prefix[0]=nums[0]
        for i in range(1,len(nums)):
            prefix[i]=prefix[i-1]+nums[i]
        def binary(target,prefix):
            l=0
            r=target
            while l<=r:
                mid=(l+r)//2
                count=target-mid+1
                windowsum=nums[target]*count
                originalsum=prefix[target]-prefix[mid]+nums[mid]
                if windowsum-originalsum>k:
                    l=mid+1
                else:
                    result=mid
                    r=mid-1
            return target-result+1
        ans=1    
        for i in range(len(nums)):
            z=binary(i,prefix)
            ans=max(ans,z)
        return ans