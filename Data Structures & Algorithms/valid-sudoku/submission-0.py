class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        cols = len(board[0])

        for row in board:
            seen_rows = set()
            for elem in row:
                if elem in seen_rows:
                    return False
                if elem != ".":
                    seen_rows.add(elem)
        
        
        
        for col in range(cols):
            seen_cols = set()
            for row in range(rows):
                if board[row][col] in seen_cols:
                    return False
                if board[row][col] != ".":
                    seen_cols.add(board[row][col])
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                seen_nums = set()
                for row in range(box_row, box_row + 3):
                    for col in range(box_col, box_col + 3):
                        if board[row][col] in seen_nums:
                            return False
                        if board[row][col] != ".":
                            seen_nums.add(board[row][col])
        return True        

