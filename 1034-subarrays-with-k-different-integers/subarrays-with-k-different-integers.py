class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        low=0
        high=0
        ibara=0
        set1={}
        ans=0
        while high<len(nums):
            if nums[high] in set1:
                set1[nums[high]]+=1
            else:
                set1[nums[high]]=1
            while len(set1)>k:
                set1[nums[low]]-=1
                if set1[nums[low]]==0:
                    del set1[nums[low]]
                low+=1
                ibara=low
            while len(set1) == k and set1[nums[low]] > 1:
                set1[nums[low]]-=1
                if set1[nums[low]]==0:
                    del set1[nums[low]]
                low+=1
            if len(set1)==k:
                ans+=1+(low-ibara)
            high+=1
        return ans
    
            
