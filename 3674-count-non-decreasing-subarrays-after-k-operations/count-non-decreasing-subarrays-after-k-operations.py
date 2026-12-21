class Solution:
    def countNonDecreasingSubarrays(self, nums: List[int], k: int) -> int:
        cumsum=[0] * len(nums)
        cumsum[0]=nums[0]
        for i in range(1,len(nums)):
            cumsum[i]=cumsum[i-1]+nums[i]
        st=[]
        ngr=[len(nums)] * len(nums)
        for i in range(len(nums)):
            while st and nums[st[-1]]<nums[i]:
                ngr[st.pop()]=i
            st.append(i)
        operations=[0] * (len(nums)+1)
        for i in range(len(nums)-1,-1,-1):
            m=ngr[i]
            segment = nums[i] * (m-i) - (
                cumsum[m-1] - (cumsum[i-1] if i > 0 else 0)
            )
            operations[i] = segment + operations[m]
            
        dq=deque()
        low=0
        high=0
        result=0
        while high<len(nums):
            while dq and nums[dq[-1]]<nums[high]:
                dq.pop()
            dq.append(high)
            while low<=high:
                m=dq[0]
                
                op = operations[low] - operations[m] + (
                nums[m] * (high-m+1)
                - (cumsum[high] - (cumsum[m-1] if m > 0 else 0))
                )
                if op<=k:
                    break
                
                if dq[0]==low:
                    dq.popleft()
                low+=1
            result+=high-low+1
            high+=1
        return result