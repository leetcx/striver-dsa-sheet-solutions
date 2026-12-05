class Solution:
    def maxConsecutiveAnswers(self, s: str, k: int) -> int:
        set1={}
        low=0
        high=0
        ans=float('-inf')
        while high<len(s):
            if s[high] in set1:
                set1[s[high]]+=1
            else:
                set1[s[high]]=1
            if len(set1)==2:
                while min(set1.values())>k:
                    set1[s[low]]-=1
                    if set1[s[low]]==0:
                        del set1[s[low]]
                    low+=1
            
            ans=max(ans,high-low+1)
            high+=1
        return ans
