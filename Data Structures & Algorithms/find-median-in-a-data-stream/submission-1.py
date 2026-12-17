class MedianFinder:

    def __init__(self):
        self.lowerHalf = [] # max heap, store neg numbers
        heapq.heapify(self.lowerHalf)
        self.upperHalf = [] # min heap
        heapq.heapify(self.upperHalf)


    def addNum(self, num: int) -> None:
        if len(self.lowerHalf) == 0 and len(self.upperHalf) == 0:
            # when initializing, just add to lower half
            heapq.heappush(self.lowerHalf, -num)
        elif len(self.lowerHalf) != 0 and len(self.upperHalf) == 0:
            if num < -self.lowerHalf[0]:
                heapq.heappush(self.lowerHalf, -num)
            else:
                heapq.heappush(self.upperHalf, num)
        else:
            if num >= self.upperHalf[0]:
                heapq.heappush(self.upperHalf, num)
            if num < self.upperHalf[0]:
                heapq.heappush(self.lowerHalf, -num)
        
        # rebalancing step
        if (abs(len(self.lowerHalf) - len(self.upperHalf)) > 1):
            if len(self.lowerHalf) > len(self.upperHalf):
                # move from lower to upper
                toAdd = -heapq.heappop(self.lowerHalf)
                heapq.heappush(self.upperHalf, toAdd)
            else:
                # move from upper to lower
                toAdd = -heapq.heappop(self.upperHalf)
                heapq.heappush(self.lowerHalf, toAdd)

    def findMedian(self) -> float:
        combinedLength = len(self.upperHalf) + len(self.lowerHalf)
        if combinedLength % 2 == 0:
            # even. Means both have the same length
            return (self.upperHalf[0] + -self.lowerHalf[0]) / 2
        else:
            # odd
            if len(self.upperHalf) > len(self.lowerHalf):
                return self.upperHalf[0]
            else:
                return -self.lowerHalf[0]
            
        