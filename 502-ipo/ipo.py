class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:

        capitalhp = list(zip(capital,profits))
        profithp = []
        heapq.heapify(capitalhp)
        while k>0:
            while capitalhp and capitalhp[0][0]<=w:
                curr = heapq.heappop(capitalhp)
                heapq.heappush(profithp,(-curr[1],curr[0]))
            if profithp:
                w -= profithp[0][0]
                heapq.heappop(profithp)
            else:
                break
            k -= 1

        return w
            
