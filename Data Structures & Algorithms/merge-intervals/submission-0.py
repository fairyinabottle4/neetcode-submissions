class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        lastAppended = None
        res = []
        for i in range(len(intervals)):
            if i == 0:
                lastAppended = intervals[i]
                res.append(intervals[i])
            
            currInt = intervals[i]
            # overlaps if the start value of current interval is less than or equal to the end value of the first interval
            if currInt[0] <= lastAppended[1]:
                # update current interval's end value to the maximum of both intervals' end values
                lastAppended[1] = max(currInt[1], lastAppended[1])
            else:
                lastAppended = currInt
                res.append(currInt)


        return res