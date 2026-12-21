class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        intervals.sort()
        count = 0
        prev = None
        for i in range(len(intervals)):
            curr = intervals[i]
            if i == 0:
                prev = curr
                continue
            # if there is an overlap with previous, remove
            # overlap means curr start < prev end
            if curr[0] < prev[1]:
                prev[1] = min(curr[1], prev[1])
                count += 1
            # else no overlap, set prev to curr
            else:
                prev = curr
        return count