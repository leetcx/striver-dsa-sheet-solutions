class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        if k == 0:
            return False

        low = 0
        high = 0
        set1 = set()

        while high < len(nums):
            if high-low <= k:
                if nums[high] in set1:
                    return True

            set1.add(nums[high])

            if high-low < k:
                high += 1
            else:
                set1.remove(nums[low])
                low += 1
                high += 1

        return False