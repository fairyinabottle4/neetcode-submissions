class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

        def bellman_ford(n, edges, src, dest, k):
            dist = [float('inf')] * n
            dist[src] = 0

            for _ in range(k + 1):
                temp = dist.copy()

                for u, v, weight in edges:
                    if dist[u] == float('inf'):
                        continue

                    if dist[u] + weight < temp[v]:
                        temp[v] = dist[u] + weight

                dist = temp

            return dist[dest]
        
        res =  bellman_ford(n, flights, src, dst, k)
        if res == float('inf'):
            return -1
        return res

        