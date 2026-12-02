class Solution:
    def maxWidthRamp(self, nums: list[int]) -> int:
        p = []

        for i in range(len(nums)):
            p.append([nums[i], i])

        p.sort()

        ans = 0
        mini = float('inf')

        for val, idx in p:
            ans = max(ans, idx - mini)
            mini = min(mini, idx)

        return ans