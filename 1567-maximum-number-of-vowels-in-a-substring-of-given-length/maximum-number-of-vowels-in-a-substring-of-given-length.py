class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        set1={}
        
        count=0
        for i in range(k):
            if s[i] in set1:
                set1[s[i]]+=1
            else:
                set1[s[i]]=1
            if s[i] in 'aeiou':
                count+=1
        ans=float('-inf')
        low=0
        high=k-1
        while high<len(s):
            ans=max(ans,count)
            if s[low] in 'aeiou':
                count-=1
            set1[s[low]]-=1
            if set1[s[low]]==0:
                del set1[s[low]]
            low+=1
            high+=1
            if high<len(s):
                if s[high] in 'aeiou':
                    count+=1
                if s[high] in set1:
                    set1[s[high]]+=1
                else:
                    set1[s[high]]=1
        return ans


        
                