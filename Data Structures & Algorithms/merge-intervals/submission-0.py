class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort by starting time
        # if the interval starts before the end of the previous one (ties count), it's overlapping

        intervals.sort(key=lambda x:x[0]) # should sort by the starting times
        
        result = [intervals[0]]

        for start, end in intervals:
            prev_end = result[-1][1]

            if start <= prev_end:
                result[-1][1] = max(result[-1][1], end)
            else:
                result.append([start, end])

        return result


