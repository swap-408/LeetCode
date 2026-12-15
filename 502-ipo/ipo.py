import heapq

class Solution:
    def findMaximizedCapital(self, k, w, profits, capital):
        capitalHeap = list(zip(capital, profits))
        heapq.heapify(capitalHeap)

        profitHeap = []

        for _ in range(k):

            # Move all affordable projects
            while capitalHeap and capitalHeap[0][0] <= w:
                c, p = heapq.heappop(capitalHeap)
                heapq.heappush(profitHeap, -p)

            if not profitHeap:
                break

            # Choose the most profitable affordable project
            w -= heapq.heappop(profitHeap)

        return w