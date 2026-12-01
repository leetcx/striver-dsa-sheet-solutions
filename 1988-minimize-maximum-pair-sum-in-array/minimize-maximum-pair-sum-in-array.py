class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums.sort()
        low=0
        high=len(nums)-1
        ans=float('-inf')
        while low<high:
            p=nums[low]+nums[high]
            ans=max(ans,p)
            low+=1
            high-=1
        return ans
