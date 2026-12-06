class Solution:
    def countCompleteSubstrings(self, word: str, k: int) -> int:
        def solve(start,end,word,k):
            ans=0
            length=end-start+1
            for unique in range(1,27):
                window=unique*k
                if window>length:
                    break
                count=[0]*26
                low=start
                goodboy=0
                for j in range(start,end+1):
                    ch=word[j]
                    idx=ord(ch)-ord('a')
                    count[idx]+=1
                    if count[idx]==k:
                        goodboy+=1
                    elif count[idx]==k+1:
                        goodboy-=1
                    if j-low+1>window:
                        idx = ord(word[low]) - ord('a')
                        if count[idx]==k+1:
                            goodboy+=1
                        elif count[idx]==k:
                            goodboy-=1
                        count[idx]-=1
                        low+=1
                    if j-low+1==window:
                        if goodboy==unique:
                            ans+=1
            return ans
                    
        last=0
        result=0
        for i in range(len(word)+1):
            if i==len(word) or abs(ord(word[i]) - ord(word[i-1]))>2:
                result+=solve(last,i-1,word,k)
                last=i
        return result
