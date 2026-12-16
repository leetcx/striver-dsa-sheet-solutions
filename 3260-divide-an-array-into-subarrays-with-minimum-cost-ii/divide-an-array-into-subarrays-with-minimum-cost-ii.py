from sortedcontainers import SortedList

class Solution:
    def minimumCost(self, nums: List[int], k: int, dist: int) -> int:
        window = SortedList(nums[1:dist+2])

        set1 = SortedList(window[:k-1])
        set2 = SortedList(window[k-1:])

        sum1 = sum(set1)
        ans = sum1

        low = 1
        high = dist+1

        while high < len(nums)-1:
            high += 1

            outgoing = nums[low]
            incoming = nums[high]

            if outgoing in set1:
                set1.remove(outgoing)
                sum1 -= outgoing
            else:
                set2.remove(outgoing)

            if incoming < set1[-1]:
                set1.add(incoming)
                sum1 += incoming
            else:
                set2.add(incoming)

            if len(set1) < k-1:
                x = set2[0]
                set2.remove(x)
                set1.add(x)
                sum1 += x

            if len(set1) > k-1:
                x = set1[-1]
                set1.remove(x)
                set2.add(x)
                sum1 -= x

            ans = min(ans, sum1)
            low += 1

        return nums[0] + ans