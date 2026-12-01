class Solution:
    def paintWalls(self, cost: list[int], time: list[int]) -> int:
        n = len(cost)
        @cache
        def solve(i,r):
            if r==0: return 0
            if i==n and r>0: return float('inf')
            paint = cost[i]+solve(i+1,max(r-time[i]-1,0))
            notpaint = solve(i+1,r)
            return min(paint,notpaint)
        res = solve(0,n)
        solve.cache_clear()
        return res