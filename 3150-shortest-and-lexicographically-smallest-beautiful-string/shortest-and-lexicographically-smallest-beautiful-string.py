class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        low=0
        high=0
        set1={}
        ans=""
        p=0
        while high<len(s):
            if s[high] in set1:
                set1[s[high]]+=1
            else:
                set1[s[high]]=1
            if '1' in set1:
                p=set1['1']
           

            while p==k:
                if ans == "" or high-low+1 < len(ans) or (high-low+1 == len(ans) and s[low:high+1] < ans):
                    ans = s[low:high+1]
                set1[s[low]]-=1
                if '1' in set1:
                    p=set1['1']
                low+=1
            high+=1
        return ans