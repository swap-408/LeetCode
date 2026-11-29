class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        arr = []
        for i in strs:
            c = 0
            for j in i:
                if j=='1': c+=1
            arr.append([len(i)-c,c])
        res =0
        @cache
        def solve(i,a,b,e):
            nonlocal res
            if a>m or b>n: return
            res = max(res,e)
            if i==len(strs):
                return
            
            
            take = solve(i+1,a+arr[i][0],b+arr[i][1],e+1)
            nottake = solve(i+1,a,b,e)
            return
        
        solve(0,0,0,0)
        return res