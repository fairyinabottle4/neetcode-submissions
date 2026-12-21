"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        startTimes = []
        endTimes = []

        for interval in intervals:
            startTimes.append(interval.start)
            endTimes.append(interval.end)

        startTimes.sort()
        endTimes.sort()
        s = 0
        e = 0
        count = 0
        res = 0
        while s < len(startTimes) and e < len(endTimes):
            if startTimes[s] < endTimes[e]:
                s += 1 # a new meeting has started
                count += 1
                res = max(res, count)
            else:
                # a meeting has ended
                e += 1
                count -= 1

        return res