"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        sorted_meetings = sorted(intervals, key=lambda x: x.start) 

        # maintain a min heap containing the end time of the last scheduled meeting in each allocated room
        # for each new meeting: if the earliest meeting time has finished, remove it
        # regardless, add the new ending time to the heap

        heap = []

        for meeting in sorted_meetings:
            if len(heap) != 0:
                earliest_end_time = heap[0]
                if meeting.start >= earliest_end_time:
                    heapq.heappop(heap)

            heapq.heappush(heap, meeting.end)

        return len(heap)

        # important syntax
        # heapq.heappush(heap, x)
        # heap[0] is peek
        # heapq.heappop(heap) is pop
        # len(heap) is size