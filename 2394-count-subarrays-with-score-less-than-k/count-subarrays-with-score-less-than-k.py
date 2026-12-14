class Solution:
    def countSubarrays(self, nums: list[int], k: int) -> int:
        set1={}
        low=0
        high=0
        cumsum=0
        ans=0
        c=0
        while high<len(nums):
            cumsum+=nums[high]
            if nums[high] in set1:
                set1[nums[high]]+=1
            else:
                set1[nums[high]]=1
            c+=1
            while cumsum*c>=k:
                cumsum-=nums[low]
                set1[nums[low]]-=1
                if set1[nums[low]]==0:
                    del set1[nums[low]]
                c-=1
                low+=1
            ans+=high-low+1
            high+=1
        return ans