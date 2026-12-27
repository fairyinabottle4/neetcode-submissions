class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        # build adjacency list
        graph = defaultdict(list)
        for u, v, t in times:
            graph[u].append((v, t))
        
        dist = [float('inf')] * (n + 1)
        dist[0] = 0
        dist[k] = 0
        heap = [(0, k)] # 0 needs to come first as this is how the heap is sorted

        while heap:
            d, u = heapq.heappop(heap)
            if d > dist[u]:
                continue
            for v, t in graph[u]:
                nd = d + t
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(heap, (nd, v))

        if max(dist) == float('inf'):
            return -1
        return max(dist)
