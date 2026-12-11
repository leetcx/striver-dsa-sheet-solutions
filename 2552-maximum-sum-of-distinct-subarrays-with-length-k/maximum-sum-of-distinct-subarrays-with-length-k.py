class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        cumsum=0
        set1={}
        for i in range(k):
            if nums[i] in set1:
                set1[nums[i]]+=1
            else:
                set1[nums[i]]=1
            cumsum+=nums[i]
        low=0
        high=k-1
        maxans=0
        while high<len(nums):
            if len(set1)==k:
                maxans=max(maxans,cumsum)
            set1[nums[low]]-=1
            cumsum-=nums[low]
            if set1[nums[low]]==0:
                del set1[nums[low]]
            low+=1
            high+=1
            if high<len(nums):
                if nums[high] in set1:
                    set1[nums[high]]+=1
                else:
                    set1[nums[high]]=1
                cumsum+=nums[high]
        return maxans
            