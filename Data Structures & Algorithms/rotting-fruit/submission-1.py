from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1
        q= deque()
        directions= [[0,-1],[0,1],[1,0],[-1,0]]
        ones = 0
        minutes = 0
        row, col = len(grid), len(grid[0])
        for i in range(row):
            for j in range(col):
                if grid[i][j]==2:
                    q.append((i,j))
                if grid[i][j]==1:
                    ones+=1
                
        while q and ones>0:
            for k in range(len(q)):
                r,c= q.popleft()
                for dr,dc in directions:
                    nr, nc = r+dr, c+dc
                    if nr<0 or nr>=row or nc<0 or nc>=col or grid[nr][nc]!=1:
                        continue
                    grid[nr][nc]=2
                    ones-=1
                    q.append((nr,nc))
            minutes+=1
        return -1 if ones>0 else minutes
        
        