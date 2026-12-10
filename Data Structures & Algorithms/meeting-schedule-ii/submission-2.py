"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        rooms = []
        intervals.sort(key=lambda interval:interval.start)
        
        for interval in intervals: 
            if len(rooms) > 0 and interval.start >= rooms[0]: 
                heapq.heappop(rooms)
            heapq.heappush(rooms, interval.end)     
        return len(rooms)