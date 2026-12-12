class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        result = []

        # for n = 4 , the board will be 
        # ["....",
        #  "....",
        #  "....",
        #  "...."]
        board = ["." * n for _ in range(n)]

        col = row = n

        def solve(n,col,board,result):
            if col == n :
                result.append(list(board))
                return
            
            for row in range(n):
                if is_safe(row,col,board,n):
                    board[row] = board[row][:col] + "Q" + board[row][col+1:]
                    solve(n,col+1,board,result)
                    board[row] = board[row][:col] + "." + board[row][col+1:]
        

        def is_safe(row,col,board,n):

            dup_row = row
            dup_col = col

            # checking if the queen is safe in the left upper diagonal
            # the value of both row and col decreases by one 
            # for a queen at (row,col) ; (7,7) -> (6,6) -> (5,5) -> ..... -> (0,0)
            while row >= 0 and col >= 0:
                if board[row][col] == "Q":
                    return False
                row -= 1
                col -= 1

            # checking if the queen is safe in the left 
            # the value of both row remains constant and col decreases by one 
            # for a queen at (row,col) ; (7,7) -> (7,6) -> (7,5) -> ..... -> (7,0)
            row = dup_row
            col = dup_col
            while col >= 0:
                if board[row][col] == "Q":
                    return False
                col -= 1

            # checking if the queen is safe in the left downward diagonal
            # the value of both row increases by one and col decreases by one
            # for a queen at (row,col) ; (7,7) -> (8,6) -> (9,5) 
            row = dup_row
            col = dup_col
            while col >= 0 and row < n:
                if board[row][col] == "Q":
                    return False
                row += 1
                col -= 1
            
            return True
        solve(n, 0, board, result)
        
        return result
            

                