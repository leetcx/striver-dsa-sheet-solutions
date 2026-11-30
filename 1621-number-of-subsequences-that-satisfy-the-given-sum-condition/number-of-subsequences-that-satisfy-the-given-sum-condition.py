class Solution:
    def numSubseq(self, nums: list[int], target: int) -> int:
        n = len(nums)
        nums.sort()
        low=0
        high=len(nums)-1
        count=0
        mod=10**9 +7
        while low<=high:
            mini=nums[low]
            maxi=nums[high]
            if mini + maxi <= target:
                count += pow(2, high-low, mod)
                low += 1
            else:
                high -= 1
        return count % mod

        
        