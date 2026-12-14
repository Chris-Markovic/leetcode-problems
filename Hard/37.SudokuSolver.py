#My solution: time complexity O(9^e) where e = number of empty spots. 

class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    for num in range(1,10):
                        board[i][j] = str(num)
                        if self.isValid(board,i,j):
                            if self.solveSudoku(board):
                                return True
                            else:
                                continue
                        else:
                            continue
                    board[i][j] = "."
                    return False
        return True            

    def isValid(self,board: list[list[str]], row: int, col: int) -> bool: #Modified to check only current row,col and box

        #row check
        nums = set()
        for element in board[row]:
            if element != ".":
                if element in nums:
                    return False
                else:
                    nums.add(element)

        #Column check

        nums = set()
        for j in range(9):
            if board[j][col] != ".":
                if board[j][col] in nums:
                    return False
                else:
                    nums.add(board[j][col])

        #Sub-box check
        curr_row = (row // 3) * 3
        curr_col = (col // 3) * 3  
        nums = set()
        for i in range(curr_row,curr_row+3):
            for j in range(curr_col, curr_col+3):
                if board[i][j] != ".":
                    if board[i][j] in nums:
                        return False
                    else:
                        nums.add(board[i][j])

        return True