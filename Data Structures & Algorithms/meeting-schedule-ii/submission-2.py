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
        sorted_intervals = sorted(intervals, key=lambda x: x.start)

        heap = []

        for interval in sorted_intervals:
            # check if a room can be reused
            if heap and interval.start >= heap[0]:
                heapq.heappop(heap)
            
            heapq.heappush(heap, interval.end)

            # push the current meeting's ending time


        return len(heap)