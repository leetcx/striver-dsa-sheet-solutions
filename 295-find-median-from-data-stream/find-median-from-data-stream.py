import heapq

class MedianFinder:

    def __init__(self):
        self.leftmax = []
        self.rightmin = []

    def addNum(self, num: int) -> None:

        if not self.leftmax or num < -self.leftmax[0]:
            heapq.heappush(self.leftmax, -num)
        else:
            heapq.heappush(self.rightmin, num)

        if len(self.leftmax) > len(self.rightmin) + 1:
            heapq.heappush(self.rightmin, -heapq.heappop(self.leftmax))

        elif len(self.leftmax) < len(self.rightmin):
            heapq.heappush(self.leftmax, -heapq.heappop(self.rightmin))

    def findMedian(self) -> float:

        if len(self.leftmax) == len(self.rightmin):
            ans = (-self.leftmax[0] + self.rightmin[0]) / 2
            return ans

        else:
            return -self.leftmax[0]