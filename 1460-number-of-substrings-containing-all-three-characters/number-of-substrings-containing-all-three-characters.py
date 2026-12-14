class Solution:
    def numberOfSubstrings(self, nums: str) -> int:
        set1={}
        low=0
        high=0
        ans=0
        n=len(nums)-1
        while high<len(nums):
            if nums[high] in 'abc':
                if nums[high] in set1:
                    set1[nums[high]]+=1
                else:
                    set1[nums[high]]=1
            while len(set1)==3:
                ans+=n-high+1
                if nums[low] in 'abc':
                    set1[nums[low]]-=1
                    if set1[nums[low]]==0:
                        del set1[nums[low]]
                low+=1
            high+=1
        return ans

            