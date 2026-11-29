class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n=len(edges)
        parent=list(range(n+1))
        rank=[0] *(n+1)
        def find(x):
            if x==parent[x]:
                return x
            parent[x]=find(parent[x])
            return parent[x]
        def union(x,y):
            parent_x=find(x)
            parent_y=find(y)
            if parent_x==parent_y:
                return
            if rank[parent_x]>rank[parent_y]:
                parent[parent_y]=parent_x
            elif rank[parent_y]>rank[parent_x]:
                parent[parent_x]=parent_y
            else:
                parent[parent_x]=parent_y
                rank[parent_y]+=1
        ans=[]
        for u,v in edges:
            parent_u=find(u)
            parent_v=find(v)
            if parent_u==parent_v:
                ans.append(u)
                ans.append(v)
                return ans
            union(u,v)
        
        
