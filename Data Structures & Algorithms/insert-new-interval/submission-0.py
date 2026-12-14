class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = []
        newStart, newEnd = newInterval
        inserted = False

        for start, end in intervals:
            if start > newEnd:
                if inserted is False:
                    result.append([newStart, newEnd])
                    inserted = True
                result.append([start, end])
            elif end < newStart:
                result.append([start, end])
            else:
                newStart = min(newStart, start)
                newEnd = max(newEnd, end)

        if inserted is False:
            result.append([newStart, newEnd])
            inserted = True
        return result