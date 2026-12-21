"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda u: u.start)
        prev = None
        for i in range(len(intervals)):
            curr = intervals[i]
            print(curr.start)
            if i == 0:
                prev = curr
                continue
            if curr.start < prev.end:
                # overlap
                return False
            prev = curr
        return True