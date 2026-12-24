class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        directions = [[0,-1],[0,1],[1,0],[-1,0]]
        count = 0
        row = len(grid)
        col = len(grid[0])

        def dfs(rows,cols):
            if rows<0 or cols<0 or rows>=row or cols>=col or grid[rows][cols]=="0":
                return
            grid[rows][cols]="0" 
            for dr, dc in directions:
                dfs(rows+dr,cols+dc)

        for i in range(row):
            for j in range(col):
                if grid[i][j]=="1":
                    dfs(i,j)
                    count+=1
        return count