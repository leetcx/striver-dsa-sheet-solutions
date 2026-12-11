
class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        consecutive=[False] * len(nums)

        for i in range(len(nums)):
            if i==0:
                consecutive[i]=True
            else:
                if nums[i]==nums[i-1]+1:
                    consecutive[i]=True

        low=0
        high=low+1
        ans=[-1]*(len(nums)-k+1)

        if k==1:
            return nums

        while high<len(nums):
            if consecutive[high]==False:
                low=high

            winsize=high-low+1

            if winsize==k:
                ans[high-k+1]=nums[high]
                if consecutive[high]==False:
                    low=high
                low+=1

            high+=1

        return ans
