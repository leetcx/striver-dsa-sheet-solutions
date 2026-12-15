class Solution:
    def maxFreeTime(self, eventTime: int, k: int, startTime: List[int], endTime: List[int]) -> int:
        gap = []

        gap.append(startTime[0])

        for i in range(1, len(startTime)):
            gap.append(startTime[i] - endTime[i-1])

        gap.append(eventTime - endTime[-1])
        count=0
        low=0
        high=0
        cumsum=0
        ans=0
        while high<len(gap):
            cumsum+=gap[high]
            count+=1
            while count>k+1:
                cumsum-=gap[low]
                count-=1
                low+=1
            ans=max(ans,cumsum)
            high+=1
        return ans

        