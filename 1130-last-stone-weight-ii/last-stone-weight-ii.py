class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        n = len(stones)
        @cache
        def solve(i,s):
            
            if i==n:
                if s<0: return float('inf')
                return s
            
            pos = solve(i+1,s+stones[i])
            neg = solve(i+1,s-stones[i])

            return min(pos,neg)
        return solve(0,0)