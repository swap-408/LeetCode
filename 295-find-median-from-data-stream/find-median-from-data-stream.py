class MedianFinder:
    
    def __init__(self):
        self.lefthp = []
        self.righthp = []
        self.n = 0

    def addNum(self, num: int) -> None:
        lhp = self.lefthp
        rhp = self.righthp
        if len(lhp)==0 or -lhp[0]>=num:
            heapq.heappush(lhp,-num)
        else:
            heapq.heappush(rhp,num)
        self.n += 1
        self.balance()

    def findMedian(self) -> float:
        if self.n%2==1: return -self.lefthp[0]
        return (-self.lefthp[0]+self.righthp[0])/2
    def balance(self):
        lhp = self.lefthp
        rhp = self.righthp

        while len(lhp) - len(rhp) >1:
            curr = -heapq.heappop(lhp)
            heapq.heappush(rhp,curr)
        while len(rhp)>len(lhp):
            curr = -heapq.heappop(rhp)
            heapq.heappush(lhp,curr)
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()