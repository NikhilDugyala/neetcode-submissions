class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        directions = [[0,-1],[0,1],[1,0],[-1,0]]
        count = 0
        row = len(grid)
        col = len(grid[0])

        def bfs(rows,cols):
            q = deque()
            q.append((rows,cols))
            grid[rows][cols]="0"
            while q:
                r,c = q.popleft()
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc
                    if nr<0 or nc<0 or nr>=row or nc>=col or grid[nr][nc]=="0":
                        continue
                    q.append((nr,nc))
                    grid[nr][nc]="0"

        for i in range(row):
            for j in range(col):
                if grid[i][j]=="1":
                    bfs(i,j)
                    count+=1
        return count