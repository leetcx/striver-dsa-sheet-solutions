class Solution:
    def minSwaps(self, nums: list[int]) -> int:
        winsize=0
        for i in range(len(nums)):
            if nums[i]==1:
                winsize+=1

        nums = nums + nums
        count=0
        maxone=0
        for i in range(winsize):
            if nums[i]==1:
                count+=1
        if winsize == 0:
            return 0
        low=0
        high=winsize-1
        while low<len(nums)//2:
            maxone=max(maxone,count)
            if nums[low]==1:
                count-=1
            low+=1
            high+=1
            if high<len(nums):
                if nums[high]==1:
                    count+=1
       
        return winsize-maxone

            
