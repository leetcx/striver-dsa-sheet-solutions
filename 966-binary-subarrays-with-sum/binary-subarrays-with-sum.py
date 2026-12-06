class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        low = 0
        high = 0
        cumsum = 0
        ans = 0
        count = 0

        while high < len(nums):
            cumsum += nums[high]

            while low<high and (nums[low]==0 or cumsum > goal):
                if nums[low]==0:
                    count+=1
                else:
                    count=0
                cumsum -= nums[low]
                low += 1
                
            if cumsum == goal:
                ans+=count+1

            high += 1

        return ans