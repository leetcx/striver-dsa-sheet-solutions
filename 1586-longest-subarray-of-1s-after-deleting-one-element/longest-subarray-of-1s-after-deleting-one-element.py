class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        limitof1 = 1
        low = 0
        high = 0
        ans = 0

        while high < len(nums):
            if nums[high] == 0 and limitof1 > 0:
                limitof1 -= 1

            elif nums[high] == 0 and limitof1 == 0:
                while nums[low] != 0:
                    low += 1
                low += 1
                

            ans = max(ans, high - low)
            high += 1

        return ans