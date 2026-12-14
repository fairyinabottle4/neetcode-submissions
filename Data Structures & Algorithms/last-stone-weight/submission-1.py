class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        neg_nums = [-num for num in stones]
        heapq.heapify(neg_nums)
        while len(neg_nums) > 1:
            x, y = -heapq.heappop(neg_nums), -heapq.heappop(neg_nums)
            if x == y:
                continue
            to_add = -(x - y)
            heapq.heappush(neg_nums, to_add)
        
        if len(neg_nums):
            return -heapq.heappop(neg_nums)
        else:
            return 0