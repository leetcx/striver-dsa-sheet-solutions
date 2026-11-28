class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
        q=deque()
        q.append(k)
        adj=[[] for _ in range(n)]
        for u,v in invocations:
            adj[u].append(v)
        suspicious=set()
        suspicious.add(k)
       
        while q:
            node=q.popleft()
            
            for neigh in adj[node]:
                if neigh not in suspicious:
                    suspicious.add(neigh)
                    q.append(neigh)
       
        ans=list(range(n))
        pg=[]
        removal=True
        for u,v in invocations:
            if u not in suspicious and v in suspicious:
                removal=False
                break
           
                
        if removal==False:
            return ans
        else:
            for p in range(n):
                if p in suspicious:
                    continue
                pg.append(p)
            return pg


