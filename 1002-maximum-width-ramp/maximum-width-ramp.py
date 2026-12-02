class Solution:
    def maxWidthRamp(self, nums: list[int]) -> int:
        n = len(nums)
        maxtoright = [-1] * n
        maxtoright[-1] = nums[-1]

        for i in range(n-2, -1, -1):
            maxtoright[i] = max(maxtoright[i+1], nums[i])

        i = 0
        j = 0
        ans = 0

        while j < n:
            if nums[i] <= maxtoright[j]:
                ans = max(ans, j-i)
                j += 1
            else:
                i += 1
                if i > j:
                    j = i

        return ans
            

        