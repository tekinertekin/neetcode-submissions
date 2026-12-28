import heapq

class MedianFinder:

    def __init__(self):
        self.left = []
        self.right = []
        

    def addNum(self, num: int) -> None:
        if not self.left and not self.right:
            heapq.heappush(self.left, -num)
            return
        if num < self.findMedian():
            heapq.heappush(self.left, -num)
        else:
            heapq.heappush(self.right, num)
        if len(self.left) > len(self.right) + 1:
            print(self.left[0])
            heapq.heappush(self.right, -heapq.heappop(self.left))
        elif len(self.right) > len(self.left) + 1:
            heapq.heappush(self.left, -heapq.heappop(self.right))


    def findMedian(self) -> float:
        if (len(self.right) + len(self.left)) % 2 == 0:
            return (-self.left[0] + self.right[0]) / 2
        return -self.left[0] if len(self.left) > len(self.right) else self.right[0]
        
        