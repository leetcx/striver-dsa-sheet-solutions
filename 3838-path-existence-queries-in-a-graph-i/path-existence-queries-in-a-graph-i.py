class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxdiff: int, queries: List[List[int]]) -> List[bool]:
        
        n=len(nums)
        parent=list(range(n))
        rank=[0] * n
        def find(x):
            if parent[x]==x:
                return x
            parent[x]=find(parent[x])
            return parent[x]
        def union(i,j):
            parent_i=find(i)
            parent_j=find(j)
            if parent_i==parent_j:
                return
            if rank[parent_i]>rank[parent_j]:
                parent[parent_j]=parent_i
            elif rank[parent_i]<rank[parent_j]:
                parent[parent_i]=parent_j
            else:
                parent[parent_j]=parent_i
                rank[parent_i]+=1
        for i in range(len(nums)-1):
            
            if abs(nums[i]-nums[i+1])<=maxdiff:
                union(i,i+1)   
        ans=[] 
        for u,v in queries:
            a=find(u)
            b=find(v)
            if a==b:
                ans.append(True)
            else:
                ans.append(False)
        return ans

