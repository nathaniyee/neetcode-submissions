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
        
        sorted_meetings = sorted(intervals, key=lambda x: x.start) # sort by start time
        
        # check if the one after starts before the current one ends

        for i in range(len(sorted_meetings) - 1):
            current_meeting = sorted_meetings[i]
            next_meeting = sorted_meetings[i + 1]

            if next_meeting.start < current_meeting.end:
                return False

        return True

