"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        sorted_intervals = sorted(intervals, key=lambda x: x.start)

        for x in range(len(sorted_intervals) - 1):
            current_meeting = sorted_intervals[x]
            next_meeting = sorted_intervals[x + 1]

            if next_meeting.start < current_meeting.end:
                return False

        return True