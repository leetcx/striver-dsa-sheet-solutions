class Solution:
    def countCompleteSubarrays(self, nums: List[int]) -> int:
        k=0
        set1={}
        for i in range(len(nums)):
            if nums[i] not in set1:
                k+=1
                set1[nums[i]]=1
        def atmost(k):
            low=0
            high=0
            main={}
            ans=0
            while high<len(nums):
                if nums[high] in main:
                    main[nums[high]]+=1
                else:
                    main[nums[high]]=1
                while len(main)>k:
                    main[nums[low]]-=1
                    if main[nums[low]]==0:
                        del main[nums[low]]
                    low+=1
                ans+=high-low+1
                high+=1
            return ans
        return atmost(k)-atmost(k-1)
            