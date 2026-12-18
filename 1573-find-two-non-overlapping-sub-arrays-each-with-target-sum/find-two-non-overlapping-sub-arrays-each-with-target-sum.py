class Solution:
    def minSumOfLengths(self, arr: list[int], target: int) -> int:
        mintill=[float('inf')] * len(arr)
        low=0
        high=0
        cumsum=0
        result=float('inf')
        bestmin=float('inf')
        while high<len(arr):
            cumsum+=arr[high]
            while cumsum>target:
                cumsum-=arr[low]
                low+=1
            if cumsum==target:
                length=high-low+1
                if low>0 and mintill[low-1] != float('inf'):
                    result=min(result,length+mintill[low-1])
                bestmin=min(bestmin,length)
            mintill[high]=bestmin
            high+=1
        return result if result!=float('inf') else -1


