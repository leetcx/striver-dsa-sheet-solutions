class Solution:
    def equalSubstring(self, s: str, t: str, maxcost: int) -> int:
        arr=[]
        for i in range(len(s)):
            arr.append(abs(ord(s[i])-ord(t[i])))
        low=0
        high=0
        cumsum=0
        ans=0
        while high<len(s):
            cumsum+=arr[high]
            while cumsum>maxcost:
                cumsum-=arr[low]
                low+=1
            ans=max(ans,high-low+1)
            high+=1
        return ans
            