from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        dq=deque()
        maxans=float('-inf')
        for i in range(k):
            while dq and nums[i]>nums[dq[-1]]:
                dq.pop()
            dq.append(i)
            if nums[i]>maxans:
                maxans=nums[i]
        ans=[]
        ans.append(maxans)
        low=0
        high=k-1
        while high<len(nums)-1:
            low+=1
            high+=1
            if dq and dq[0]<low:
                dq.popleft()
            while dq and nums[high]>nums[dq[-1]]:
                dq.pop()
            dq.append(high)
            ans.append(nums[dq[0]])
            
        return ans
        