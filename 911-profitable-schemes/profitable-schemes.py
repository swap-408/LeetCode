class Solution:
    def profitableSchemes(self, n: int, minProfit: int, group: list[int], profit: list[int]) -> int:
        l = len(group)
        @cache
        def solve(i,r,p):
            if r<0: return 0
            
            if i==len(group): 
                return 1 if p>= minProfit else 0

            take = solve(i+1,r-group[i],min(p+profit[i],minProfit))
            nottake = solve(i+1,r,p)

            return (take+nottake)%(10**9+7)
        return solve(0,n,0)