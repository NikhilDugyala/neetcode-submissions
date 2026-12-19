class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        rows, cols = len(grid), len(grid[0])
        directions = [[-1,0],[1,0],[0,1],[0,-1]]
        island =0
        visited = set()

        def dfs(row,col):
            if (row<0 or col<0 or row>=rows or col>=cols or (row,col) in visited or grid[row][col]=="0"):
                return
            visited.add((row,col))
            for dr,dc in directions:
                dfs(row+dr,col+dc)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c]=="1" and (r,c ) not in visited:
                    dfs(r,c)
                    
                    island+=1
        
        return island