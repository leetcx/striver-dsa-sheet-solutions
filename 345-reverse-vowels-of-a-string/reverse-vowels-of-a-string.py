class Solution:
    def reverseVowels(self, s: str) -> str:
        low=0
        high=len(s)-1
        newstr=[0] * len(s)
        while low<=high:
            if s[low] in "aeiouAEIOU" and s[high] in "aeiouAEIOU":
                newstr[low]=s[high]
                newstr[high]=s[low]
                low+=1
                high-=1
            elif s[low] in "aeiouAEIOU" and s[high] not in "aeiouAEIOU":
                newstr[high]=s[high]
                high-=1
                
            elif s[low] not in "aeiouAEIOU" and s[high]  in "aeiouAEIOU":
                newstr[low]=s[low]
                low+=1
            elif s[low] not in "aeiouAEIOU" and s[high] not in "aeiouAEIOU":
                newstr[low]=s[low]
                newstr[high]=s[high]
                high-=1
                low+=1
        return "".join(newstr)
        

                        
            



