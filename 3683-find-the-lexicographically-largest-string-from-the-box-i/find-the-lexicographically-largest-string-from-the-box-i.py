class Solution:
    def answerString(self, word: str, numFriends: int) -> str:
        if numFriends==1:
            return word
        start=0
        maxi=word[0]
        n=len(word)
        for i in range(1,len(word)):
            if maxi<word[i]:
                start=i
                maxi=max(maxi,word[i])

        i=start
        j=start+1
        while j<len(word):
            if word[j]==maxi:
                k=1   
                while i+k<len(word) and j+k<len(word):
                
               
                    if word[i+k]==word[j+k]:
                        k+=1
                    elif word[i+k]>word[j+k]:
                    
                        break
                    else:
                        i=j
                        break
            j+=1
        limit=n-(numFriends-1)
        counting=min(limit,n-i)
        return word[i:i+counting]
    
                    