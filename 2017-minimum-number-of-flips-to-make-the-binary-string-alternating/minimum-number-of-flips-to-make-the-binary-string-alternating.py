class Solution:
    def minFlips(self, s: str) -> int:
        n=len(s)
        s=s+s
        pattern=[]
        for i in range(len(s)):
            if i%2==0:
                pattern.append('1')
            else:
                pattern.append('0')
        pattern2=[]
        for i in range(len(s)):
            if i%2==0:
                pattern2.append('0')
            else:
                pattern2.append('1')
        def mini(pattern):
            flip=0
            ans=float('inf')
            low=0
            high=0
            while high<len(s):
                if s[high]!=pattern[high]:
                    flip+=1
                if high-low+1==n:
                    ans=min(ans,flip)
                    if s[low]!=pattern[low]:
                        flip-=1
                    low+=1
                high+=1
            return ans
        return min(mini(pattern),mini(pattern2))
