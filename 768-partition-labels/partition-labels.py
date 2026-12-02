class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        set1={}
        for i in range(len(s)):
            set1[s[i]]=i
        low=0
        high=set1[s[low]]
        ans=[]
        ans.append(0)
        while low<len(s):
            
            if low==high:
                ans.append(low)
            
            low+=1
            if low<len(s):
                high=max(high,set1[s[low]])
           
        mainans=[]
        for i in range(1,len(ans)):
            mainans.append(ans[i]-ans[i-1])
        mainans[0]+=1
        return mainans

            
