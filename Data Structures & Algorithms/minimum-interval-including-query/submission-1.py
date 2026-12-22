class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        minHeap = []
        res = {}
        i = 0

        # Our first job is to add all the intervals into the min heap. Each tuple consists of (length of interval, end point). But we only need to add as many intervals as there are queries. Meaning, if there are fewer queries than intervals, we don't add all the intervals. 
        # for each query, we find all suitable intervals. As long as the interval start is before the query, we add it into the min heap. 
        for q in sorted(queries):
            while i < len(intervals) and intervals[i][0] <= q:
                l, r = intervals[i]
                heapq.heappush(minHeap, (r - l + 1, r))
                i += 1
            
            # the minHeap will already have the smallest length interval at the first position. However, it is possible that the smallest length interval does not contain the position of the query, so we have to pop all the intervals whose endpoint is less than the query
            while minHeap and minHeap[0][1] < q:
                heapq.heappop(minHeap)
            # set the query as key and the interval as value if the min heap is not empty
            res[q] = minHeap[0][0] if minHeap else -1
        # transform the dict into array
        return [res[q] for q in queries]
        