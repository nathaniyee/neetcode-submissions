"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) == 0 or len(intervals) == 1:
            return True

        sorted_intervals = sorted(intervals, key=lambda x:x.start)

        for x in range(len(sorted_intervals) - 1):
            current_meeting = sorted_intervals[x].end
            next_meeting = sorted_intervals[x + 1].start

            if next_meeting < current_meeting:
                return False

        return True