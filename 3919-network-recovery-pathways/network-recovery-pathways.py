class Solution:
    def findMaxPathScore(self, edges: List[List[int]], online: List[bool], k: int) -> int:
        n=len(online)
        adj=[[] for _ in range(n)]
        maxedge=float('-inf')
        minedge=float('inf')
        for u,v,w in edges:
            if online[u]==False or online[v]==False:
                continue
            maxedge=max(maxedge,w)
            minedge=min(minedge,w)
            adj[u].append((v,w))
        def check(mid,adj):
            minheap=[]
            heapq.heappush(minheap,(0,0))
            distance=[float('inf')] * n
            distance[0]=0
            while minheap:
                cost,node=heapq.heappop(minheap)
                if cost>k:
                    return False
                if node==n-1:
                    return True
                if cost>distance[node]:
                    continue
                for neigh in adj[node]:
                    nodo=neigh[0]
                    wt=neigh[1]
                    if wt<mid:
                        continue
                    if cost+wt<distance[nodo]:
                        distance[nodo]=cost+wt
                        heapq.heappush(minheap,(cost+wt,nodo))
            return False

                
        l=minedge
        r=maxedge
        ans=-1
        while l<=r:
            mid=(l+r)//2
            if check(mid,adj):
                ans=mid
                l=mid+1
            else:
                r=mid-1
        return ans
            