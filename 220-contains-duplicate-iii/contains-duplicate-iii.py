from sortedcontainers import SortedDict
class Solution:
    def containsNearbyAlmostDuplicate(self, nums: list[int], indexDiff: int, valueDiff: int) -> bool:
        if indexDiff==0:
            return False
        set1=SortedDict()
        low=0
        high=0
        while high<len(nums):
            if low!=high:
                if abs(low-high)<=indexDiff:
                    if set1:
                        idx = set1.bisect_left(nums[high]-valueDiff)
                        if idx<len(set1):
                            key = set1.keys()[idx]
                            if key<=nums[high]+valueDiff:
                                return True
            if nums[high] in set1:
                set1[nums[high]]+=1
            else:
                set1[nums[high]]=1
            if abs(high-low)>=indexDiff:

                set1[nums[low]]-=1
                if set1[nums[low]]==0:
                    del set1[nums[low]]
                low+=1
            high+=1
        return False

                            

