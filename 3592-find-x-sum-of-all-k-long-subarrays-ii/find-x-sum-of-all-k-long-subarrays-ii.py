from sortedcontainers import SortedDict
from typing import List

class Solution:
    def findXSum(self, nums: List[int], k: int, x: int) -> List[int]:
        top = SortedDict()
        freq = {}
        remaining = SortedDict()
        low = 0
        high = 0
        count = 0
        total = 0
        ans = []

        while high < len(nums):

            if nums[high] in freq:
                old = (freq[nums[high]], nums[high])

                if old in top:
                    top.pop(old)
                    total -= old[0] * old[1]
                elif old in remaining:
                    remaining.pop(old)

                freq[nums[high]] += 1
            else:
                freq[nums[high]] = 1

            new = (freq[nums[high]], nums[high])

            if len(top) < x:
                top[new] = nums[high]
                total += new[0] * new[1]
            else:
                if new > top.peekitem(0)[0]:
                    old = top.popitem(0)[0]
                    total -= old[0] * old[1]

                    remaining[old] = old[1]
                    top[new] = nums[high]
                    total += new[0] * new[1]
                else:
                    remaining[new] = nums[high]

            if high - low + 1 == k:
                ans.append(total)

                old1 = (freq[nums[low]], nums[low])

                if old1 in top:
                    top.pop(old1)
                    total -= old1[0] * old1[1]
                else:
                    remaining.pop(old1)

                freq[nums[low]] -= 1

                if freq[nums[low]] > 0:
                    new1 = (freq[nums[low]], nums[low])
                    remaining[new1] = nums[low]
                else:
                    del freq[nums[low]]

                if len(top) < x and remaining:
                    new1 = remaining.popitem(-1)[0]
                    top[new1] = new1[1]
                    total += new1[0] * new1[1]

                low += 1

            high += 1

        return ans