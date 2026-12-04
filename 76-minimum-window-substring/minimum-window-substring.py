class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(s)<len(t):
            return ""

        set1={}
        for i in t:
            if i in set1:
                set1[i]+=1
            else:
                set1[i]=1
        ans={}
        for i in range(len(t)):
            if s[i] not in ans:
                ans[s[i]]=1
            else:
                ans[s[i]]+=1
        low=0
        high=len(t)-1
        mainans=""
        minlen=float('inf')
        def check(ans,set1):
            count=0
            for p in ans:
                if p in set1 and ans[p]>=set1[p]:
                    count+=1
            if count>=len(set1):
                return True
            return False
            
        while high<len(s):
            if check(ans,set1):
                if minlen>high-low+1:
                    mainans=s[low:high+1]
                    minlen=high-low+1
                ans[s[low]]-=1
                if ans[s[low]]==0:
                    del ans[s[low]]
                low+=1
            else:
                high+=1
                if high<len(s):
                    if s[high] in ans:
                        ans[s[high]]+=1
                    else:
                        ans[s[high]]=1
        return mainans
                
                
            
                
        
