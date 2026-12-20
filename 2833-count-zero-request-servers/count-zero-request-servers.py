class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key=lambda x:x[1])
        modify=[]
        for i in range(len(queries)):
            modify.append((queries[i],i))
        modify.sort()   
        set1={}
        i=0
        j=0
        result=[0] * len(queries)
        for time,idx in modify:
            start=time-x
            end=time
            while j<len(logs) and logs[j][1]<=end:
                if logs[j][0] in set1:
                    set1[logs[j][0]]+=1
                else:
                    set1[logs[j][0]]=1
                j+=1
            while i<len(logs) and logs[i][1]<start:
                set1[logs[i][0]]-=1
                if set1[logs[i][0]]==0:
                    del set1[logs[i][0]]
                i+=1
            result[idx]=n-len(set1)
        return result

