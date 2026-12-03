class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        if not dominoes:
            return ""
        right=[-1] * len(dominoes)
        left=[-1] * len(dominoes)
        if dominoes[0]=='.' or dominoes[0]=='L':
            right[0]=-1
        else:
            right[0]=0
        if dominoes[-1]=='.' or dominoes[-1]=='R':
            left[-1]=-1
        else:
            left[-1]=len(dominoes)-1
        for i in range(1,len(dominoes)):
            
            
            if dominoes[i]=='R':
                right[i]=i
            elif  dominoes[i]=='.' :
                right[i]=right[i-1]
        for i in range(len(dominoes)-2,-1,-1):
            
            
            if dominoes[i]=='L' :
                left[i]=i
            elif  dominoes[i]=='.' :
                left[i]=left[i+1]
        result = ['.'] * len(dominoes)
        for i in range(len(dominoes)):
            if dominoes[i] == 'R' or dominoes[i] == 'L':
                result[i] = dominoes[i]
                continue

            elif right[i]==-1 and left[i]==-1:
                result[i]='.'
            elif right[i]==-1:
                result[i]='L'
            elif left[i]==-1:
                result[i]='R'
            else:
                dright=abs(i-right[i])
                dleft=abs(i-left[i])
                if dright>dleft:
                    result[i]='L'
                elif dleft>dright:
                    result[i]='R'
                else:
                    result[i]='.'
        
        return "".join(result)

        
                   