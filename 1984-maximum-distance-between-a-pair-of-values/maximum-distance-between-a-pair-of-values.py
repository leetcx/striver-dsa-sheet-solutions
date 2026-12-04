class Solution:
    def maxDistance(self, nums1: list[int], nums2: list[int]) -> int:
        low=0
        high=0
        ans=0
        while low<len(nums1) and high<len(nums2):

            if low<=high and  nums1[low]<=nums2[high]:
                ans=max(ans,high-low)
                high+=1
            elif low>high:
                high=low

            else:
                low+=1
        return ans

