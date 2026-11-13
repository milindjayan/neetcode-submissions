"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        sorted_intervals = sorted(intervals, key=lambda x:x.start)
        for i in range(1, len(intervals)):
            first_interval = sorted_intervals[i - 1].end
            second_interval = sorted_intervals[i].start
            if first_interval > second_interval:
                return False
        return True



            
