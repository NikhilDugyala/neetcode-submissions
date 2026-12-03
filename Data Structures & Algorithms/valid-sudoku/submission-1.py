class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_set = [set() for i in range(9)]
        col_set = [set() for i in range(9)]
        subgrid_set = [[set() for i in range(3)] for i in range(3)]
        for r in range(9):
            for c in range(9):
                if board[r][c] ==".":
                    continue

                if board[r][c] in row_set[r]:
                    return False
                
                if board[r][c] in col_set[c]:
                    return False
                
                if board[r][c] in subgrid_set[r//3][c//3]:
                    return False
                
                row_set[r].add(board[r][c])
                col_set[c].add(board[r][c])
                subgrid_set[r//3][c//3].add(board[r][c])

        return True