import heapq

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: int) -> int:
        adj = [[] for _ in range(n)]

        for u, v, w in edges:
            adj[u].append((v, w))

        minheap = []
        heapq.heappush(minheap, (0, 0, 1))

        distance = [[float('inf')] * (k + 1) for _ in range(n)]
        distance[0][1] = 0

        while minheap:
            dist, node, consec = heapq.heappop(minheap)

            if dist > distance[node][consec]:
                continue

            if node == n - 1:
                return dist

            for neigh in adj[node]:
                nody = neigh[0]
                wt = neigh[1]

                if labels[nody] == labels[node]:
                    new_consec = consec + 1
                else:
                    new_consec = 1

                if new_consec > k:
                    continue

                if distance[nody][new_consec] > dist + wt:
                    distance[nody][new_consec] = dist + wt
                    heapq.heappush(minheap, (dist + wt, nody, new_consec))

        return -1