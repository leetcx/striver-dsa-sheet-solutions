class Solution:
    def shortestSubarray(self, nums: list[int], k: int) -> int:
        prefsum=[0] * (len(nums)+1)
        prefsum = [0] * (len(nums)+1)

        for i in range(len(nums)):
            prefsum[i+1] = prefsum[i] + nums[i]
        dq=deque()
        high=0
        ans=float('inf')
        while high<len(prefsum):
           
            while dq and prefsum[dq[-1]]>prefsum[high]:
                dq.pop()
            dq.append(high)
            while dq and prefsum[high] - prefsum[dq[0]] >= k:
                ans=min(ans,high-dq[0])
                dq.popleft()
           
            high+=1
        return ans if ans != float('inf') else -1
        
                


