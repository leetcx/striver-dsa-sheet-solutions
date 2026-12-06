class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        pref={0:1}
        cumsum=0
        ans=0
        for i in range(len(nums)):
            cumsum+=nums[i]
            target=cumsum-goal
            if target in pref:
                ans+=pref[target]
            if cumsum in pref:
                pref[cumsum]+=1
            
            else:
                pref[cumsum]=1
                
        return ans
        
        