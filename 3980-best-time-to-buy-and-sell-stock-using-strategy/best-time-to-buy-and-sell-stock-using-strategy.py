class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        original = 0
        for i in range(len(prices)):
            original += prices[i] * strategy[i]

        low = 0
        high = 0
        currprofit = 0
        modified = 0
        ans = 0

        while high < len(prices):
            currprofit += prices[high] * strategy[high]

            if high-low+1 <= k//2:
                modified += 0 * prices[high]
            else:
                modified += prices[high]

            if high-low+1 == k:
                ans = max(ans, modified-currprofit)

                currprofit -= prices[low] * strategy[low]

                # Old first-half boundary moves into second half
                modified -= prices[low+k//2]

                low += 1

            high += 1

        return original + ans