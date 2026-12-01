class Solution:
    def numberOfGoodPartitions(self, nums: List[int]) -> int:
        n=len(nums)    
        set1={}
        mod=10**9+7
        for i in range(len(nums)):
            set1[nums[i]]=i
        i=0
        j=set1[nums[0]]
        count=1
        while i<n:
            if i>j:
                count=2*count % mod
            if j<set1[nums[i]]:
                j=set1[nums[i]]
            i+=1
        return count
