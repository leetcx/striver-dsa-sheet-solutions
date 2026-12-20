
from sortedcontainers import SortedList

class Solution:
    def minOperations(self, nums: List[int], x: int, k: int) -> int:
        n = len(nums)
        median = [0] * (n-x+1)
        costs = [0] * (n-x+1)

        left = SortedList()
        right = SortedList()
        leftsum = 0
        rightsum = 0

        i = 0
        while i < x:
            left.add(nums[i])
            leftsum += nums[i]
            i += 1

        while len(left) > (x+1)//2:
            val = left.pop()
            leftsum -= val
            right.add(val)
            rightsum += val

        i = 0
        while i < n-x+1:
            med = left[-1]
            median[i] = med

            L = len(left)
            R = len(right)

            costs[i] = med*L - leftsum + rightsum - med*R

            if i == n-x:
                break

            old = nums[i]
            new = nums[i+x]

            if old <= med:
                left.remove(old)
                leftsum -= old
            else:
                right.remove(old)
                rightsum -= old

            if new <= med:
                left.add(new)
                leftsum += new
            else:
                right.add(new)
                rightsum += new

            while len(left) > (x+1)//2:
                val = left.pop()
                leftsum -= val
                right.add(val)
                rightsum += val

            while len(left) < (x+1)//2:
                val = right.pop(0)
                rightsum -= val
                left.add(val)
                leftsum += val

            i += 1

        dp = [[-1] * (k+1) for _ in range(n+1)]

        def solve(i, count):
            if count == k:
                return 0

            if i + (k-count)*x > n:
                return float('inf')

            if dp[i][count] != -1:
                return dp[i][count]

            take = costs[i] + solve(i+x, count+1)
            skip = solve(i+1, count)

            dp[i][count] = min(take, skip)
            return dp[i][count]

        return solve(0, 0)
