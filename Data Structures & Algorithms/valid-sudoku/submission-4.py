class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = [0 for i in range(9)]
        col = [0 for i in range(9)]
        grid = [0 for i in range(9)]

        for i in range(9):
            for j in range(9):
                ele = board[i][j]
                if ele==".":
                    continue
                mask = 1<<(int(ele)-1)
                if row[i]&mask!=0:
                    return False
                
                if col[j]&mask!=0:
                    return False
                
                idx = (i//3)*3+(j//3)
                if grid[idx]&mask!=0:
                    return False
                
                row[i]|=mask
                col[j]|=mask
                grid[idx]|=mask
        return True