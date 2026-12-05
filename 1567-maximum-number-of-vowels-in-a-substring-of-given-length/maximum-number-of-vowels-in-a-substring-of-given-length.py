class Solution:
    def maxVowels(self, s: str, k: int) -> int:
      
        
        count=0
        for i in range(k):
            
            if s[i] in 'aeiou':
                count+=1
        ans=float('-inf')
        low=0
        high=k-1
        while high<len(s):
            ans=max(ans,count)
            if s[low] in 'aeiou':
                count-=1
            
            low+=1
            high+=1
            if high<len(s):
                if s[high] in 'aeiou':
                    count+=1
                
                   
        return ans


        
                