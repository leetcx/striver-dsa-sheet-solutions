class Solution:
    def continuousSubarrays(self, nums: List[int]) -> int:
        maxq=deque()
        minq=deque()
        low=0
        high=0
        ans=0
        while high<len(nums):
            while maxq and nums[maxq[-1]]<nums[high]:
                maxq.pop()
            maxq.append(high)
            while minq and nums[minq[-1]]>nums[high]:
                minq.pop()
            minq.append(high)
            while nums[maxq[0]]-nums[minq[0]]>2:
                if maxq and maxq[0]==low:
                    maxq.popleft()
                if minq and minq[0]==low:
                    minq.popleft()
                low+=1
            ans+=high-low+1
            high+=1
        return ans
        
        