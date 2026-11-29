class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        dp = [[0]*(n+1) for _ in range(m+1)]
        for s in strs:
            o = 0
            
            for j in s:
                if j=='1': o +=1 
            z = len(s)-o
            for i in range(m,z-1,-1):
                for j in range(n,o-1,-1):
                    dp[i][j] = max(dp[i][j],dp[i-z][j-o]+1)
        return dp[m][n]
