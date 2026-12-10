#My solution: time complexity O(1) because it always has the same input -> does the same work.

class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        #row check
        for row in board:
            nums = set()
            for element in row:
                if element != ".":
                    if element in nums:
                        return False
                    else:
                        nums.add(element)
        
        #Column check
        for i in range(len(board[0])):
            nums = set()
            for j in range(len(board[0])):
                if board[j][i] != ".":
                    if board[j][i] in nums:
                        return False
                    else:
                        nums.add(board[j][i])

        #Sub-box check
        curr_row = 0
        curr_col = 0
        for x in range(3):
            for m in range(3):
                nums = set()
                for i in range(curr_row,curr_row+3):
                    for j in range(curr_col, curr_col+3):
                        if board[j][i] != ".":
                            if board[j][i] in nums:
                                return False
                            else:
                                nums.add(board[j][i])
                curr_col += 3
            curr_row += 3
            curr_col = 0
       

        return True

