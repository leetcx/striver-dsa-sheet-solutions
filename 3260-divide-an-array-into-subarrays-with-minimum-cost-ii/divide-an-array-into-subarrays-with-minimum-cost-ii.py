from sortedcontainers import SortedList

class Solution:
    def minimumCost(self, nums: List[int], k: int, dist: int) -> int:
        initial=SortedList(nums[1:dist+2])
        top=SortedList(initial[:k-1])
        remaining=SortedList(initial[k-1:])
        sum1=sum(top)
        ans=sum1
        
        low=2
        high=dist+low
        while high<len(nums):
            outgoing=nums[low-1]
            incoming=nums[high]
            if outgoing in top:
                top.remove(outgoing)
                sum1-=outgoing
            else:
                remaining.remove(outgoing)
            if len(top)<k-1 and remaining:
                p=remaining[0]
                remaining.remove(p)
                top.add(p)
                sum1+=p
            if len(top) < k-1:
                top.add(incoming)
                sum1 += incoming

            elif incoming < top[-1]:
                p = top[-1]
                top.remove(p)
                sum1 -= p
                remaining.add(p)

                top.add(incoming)
                sum1 += incoming

            else:
                remaining.add(incoming)
            ans=min(ans,sum1)
            high+=1
            low+=1
        return nums[0]+ans
            
            
