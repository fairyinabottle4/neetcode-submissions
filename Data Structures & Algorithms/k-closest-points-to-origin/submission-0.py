class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

    
        dist = [(-math.sqrt(x ** 2 + y ** 2), x, y) for x, y in points]
        heapq.heapify(dist)
        while len(dist) > k:
            heapq.heappop(dist)
        res = [[x, y] for dist, x, y in dist]
        print(res)
        return res