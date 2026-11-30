class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        firstpos=0
        for i in range(len(nums)-1):
            if nums[i] != nums[i+1]:
                firstpos+=1
                nums[firstpos]=nums[i+1]
        return firstpos+1
               
