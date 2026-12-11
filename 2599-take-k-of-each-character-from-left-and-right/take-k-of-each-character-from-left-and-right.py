class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        freq = {'a': 0, 'b': 0, 'c': 0}
        for i in range(len(s)):
            if s[i] not in freq:
                freq[s[i]]=1
            else:
                freq[s[i]]+=1
        low=0
        high=0
        maxans=0
        if freq['a'] < k or freq['b'] < k or freq['c'] < k:
            return -1
        while high<len(s):
            freq[s[high]]-=1
            while freq['a']<k or freq['b']<k or freq['c']<k:
                
                
                freq[s[low]]+=1
                low+=1
            maxans=max(maxans,high-low+1)
            high+=1
        return len(s)-maxans

