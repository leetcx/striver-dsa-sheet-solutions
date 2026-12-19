from collections import deque
class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        low=0
        high=0
        minq=deque()
        maxq=deque()
        count=0
        while high<len(nums):
            while maxq and nums[maxq[-1]]<nums[high]:
                maxq.pop()
            maxq.append(high)
            while minq and nums[minq[-1]]>nums[high]:
                minq.pop()
            minq.append(high)
            p=minq[0]
            z=maxq[0]
            while abs(nums[z]-nums[p])>limit:
                if minq and minq[0] == low:
                    minq.popleft()
                if maxq and maxq[0]==low:
                    maxq.popleft()
                low+=1
                p=minq[0]
                z=maxq[0]
            count=max(count,high-low+1)
            high+=1
        return count
                