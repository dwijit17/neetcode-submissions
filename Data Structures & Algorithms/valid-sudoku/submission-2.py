class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            hs = set()
            for ele in row:
                if (ele in hs) and (ele!="."):
                    return False
                hs.add(ele)
        
        for i in range(9):
            hs = set()
            for j in range(9):
                if (board[j][i] in hs) and (board[j][i]!="."):
                    return False
                hs.add(board[j][i])
        
        arr = [[set() for _ in range(3)] for i in range(3)]
        # print(arr)
        for i in range(9):
            for j in range(9):
                if (board[i][j] in arr[i//3][j//3]) and (board[i][j]!="."):
                    # print(arr)
                    return False
                arr[i//3][j//3].add(board[i][j])
        return True
