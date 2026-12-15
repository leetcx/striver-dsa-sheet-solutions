class Solution:
    def totalFruit(self, nums: list[int]) -> int:
        set1={}
        low=0
        high=0
        cumsum=0
        ans=0
        while high<len(nums):
            
            if nums[high] in set1:
                set1[nums[high]]+=1
            else:
                set1[nums[high]]=1
            while len(set1)>2:
                cumsum-=nums[low]
                set1[nums[low]]-=1
                if set1[nums[low]]==0:
                    del set1[nums[low]]
                low+=1
            ans=max(ans,high-low+1)
            high+=1
        return ans

