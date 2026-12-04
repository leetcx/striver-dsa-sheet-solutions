class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        low=0
        high=0
        sum1=nums[0]
        ans=float('inf')
        while low<=high and high<len(nums):
            
            if sum1>=target:
                ans=min(ans,high-low+1)
                sum1-=nums[low]
                low+=1
            
            else:
                high+=1
                if high<len(nums):
                    sum1+=nums[high]
        return 0 if ans==float('inf') else ans


