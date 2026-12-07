class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        low=0
        high=0
        z=max(nums)
        ans=0
        n=len(nums)
        count=0
        while high<len(nums):
            if nums[high]==z:
                count+=1
            while count>=k:
                ans+=1+n-high-1
                if nums[low]==z:
                    count-=1
                low+=1
            high+=1
        return ans
            