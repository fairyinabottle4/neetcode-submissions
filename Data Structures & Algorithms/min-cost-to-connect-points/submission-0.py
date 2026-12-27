class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        
        adj_list = defaultdict(list)
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                u = tuple(points[i])
                v = tuple(points[j])
                dist = abs(u[0] - v[0]) + abs(u[1] - v[1])
                adj_list[u].append((dist, v))
                adj_list[v].append((dist, u))

        def prim(graph, start):
            visited = set()
            heap = [(0, start)]
            total_cost = 0

            while heap:
                cost, u = heapq.heappop(heap)

                if u in visited:
                    continue

                visited.add(u)
                total_cost += cost

                for weight, v in graph[u]:
                    if v not in visited:
                        heapq.heappush(heap, (weight, v))

            return total_cost
        
        return (prim(adj_list, tuple(points[0])))