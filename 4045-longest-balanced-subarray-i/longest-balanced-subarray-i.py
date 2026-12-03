class Solution:
    def longestBalanced(self, nums: List[int]) -> int:
        ans=float('-inf')
        
            

           
        for i in range(len(nums)):
            setforodd={}
            setforeven={}
            if nums[i]%2==0 and nums[i] not in setforeven:
                setforeven[nums[i]]=1
            elif nums[i]%2==0 :
                setforeven[nums[i]]+=1
            if nums[i]%2==1 and nums[i] not in setforodd:
                setforodd[nums[i]]=1
            elif nums[i]%2==1 :
                setforodd[nums[i]]+=1
            
            for j in range(i+1,len(nums)):
                if nums[j]%2==0 and nums[j] not in setforeven:
                    setforeven[nums[j]]=1
                elif nums[j]%2==0 :
                    setforeven[nums[j]]+=1
                if nums[j]%2==1 and nums[j] not in setforodd:
                    setforodd[nums[j]]=1
                elif nums[j]%2==1 :
                    setforodd[nums[j]]+=1
                if len(setforodd)==len(setforeven):
                    ans=max(ans,abs(i-j)+1)
        return ans if ans!= float('-inf') else 0
                       
