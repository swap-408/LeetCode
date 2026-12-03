class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        m = len(grid)
        n = len(grid[0])
        if k>=(m+n-3):
            return m+n-2
        q = deque([(0,0,k,0)])
        dir = [(0,1),(1,0),(0,-1),(-1,0)]
        vis = [[-1] * n for _ in range(m)]
        vis[0][0] = k

        while q:
            r,c,rem,steps = q.popleft()
            if r==m-1 and c==n-1:
                return steps
            for dr,dc in dir:
                nr, nc = r+dr,c+dc
                if not (0<=nr<m and 0<=nc<n):
                    continue
                nk = rem - grid[nr][nc]
                if nk<0 or nk <= vis[nr][nc]:
                    continue
                vis[nr][nc] = nk
                q.append((nr,nc,nk,steps+1))
        return -1


