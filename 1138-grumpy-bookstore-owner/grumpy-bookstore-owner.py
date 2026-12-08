class Solution:
    def maxSatisfied(self, customer: list[int], grumpy: list[int], minutes: int) -> int:
        initialsum=0
        for i in range(len(customer)):
            if grumpy[i]==0:
                initialsum+=customer[i]
        low=0
        high=minutes-1
        currsum=0
        for i in range(minutes):
            if grumpy[i]==1:
                currsum+=customer[i]
        ans=float('-inf')
        while high<len(customer):
            ans=max(ans,currsum)
            if grumpy[low]==1:
                currsum-=customer[low]
            low+=1
            high+=1
            if high<len(customer):
                if grumpy[high]==1:
                    currsum+=customer[high]
        return initialsum+ans


