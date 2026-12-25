class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        max_area = 0
        row = len(grid)
        col = len(grid[0])
        directions = [[0,1],[0,-1],[1,0],[-1,0]]

        def dfs(r,c):
            if r<0 or r>=row or c<0 or c>=col or grid[r][c]!=1:
                return 0
            grid[r][c]=0
            area=1
            for dr,dc in directions:
                area+=dfs(r+dr,c+dc)
            return area



        for i in range(row):
            for j in range(col):
                if grid[i][j]==1:
                    max_area = max( dfs(i,j),max_area)
        
        return max_area