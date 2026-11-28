class Solution:
    def minCost(self, maxtime: int, edges: list[list[int]], passingfees: list[int]) -> int:
        n=len(passingfees)
        adj=[[] for _ in range(n)]
        for u,v,w in edges:
            adj[u].append((v,w))
            adj[v].append((u,w))
        minheap=[]
        heapq.heappush(minheap,(passingfees[0],0,0))
        dp = [[float('inf')] * (maxtime + 1) for _ in range(n)]
        dp[0][0] = passingfees[0]
        while minheap:
            cost,node,time=heapq.heappop(minheap)
            if node==n-1:
                return cost
            if cost>dp[node][time]:
                continue
            for neigh in adj[node]:
                nody=neigh[0]
                wt=neigh[1]
                newcost=cost+passingfees[nody]
                newtime=time+wt
                if newtime>maxtime:
                    continue
                if newcost<dp[nody][newtime]:
                    dp[nody][newtime]=newcost
                    heapq.heappush(minheap,(newcost,nody,newtime))
        return -1