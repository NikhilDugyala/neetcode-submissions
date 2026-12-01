class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        if not matrix or not matrix[0]:
            return
        
        row, col = len(matrix), len(matrix[0])

        row_set, col_set = set(), set()

        # first iteration add zeros into sets

        for r in range(row):
            for c in range(col):
                if matrix[r][c] ==0:
                    row_set.add(r)
                    col_set.add(c)

        # second iter, make the rows, cols in sets to zero
        for r in range(row):
            for c in range(col):
                if r in row_set or c in col_set:
                    matrix[r][c]=0

        