class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # Check rows
        for i in range(9):
            filtred = [cell for cell in board[i] if cell != "."]
            if len(filtred) != len(set(filtred)):
                return False

        # Check columns
        for j in range(9):
            filtred = []
            for i in range(9):
                if board[i][j] != ".":
                    filtred.append(board[i][j])

            if len(filtred) != len(set(filtred)):
                return False

        # Check 3x3 boxes
        for row_start in range(0, 9, 3):
            for col_start in range(0, 9, 3):
                filtred = []

                for i in range(row_start, row_start + 3):
                    for j in range(col_start, col_start + 3):
                        if board[i][j] != ".":
                            filtred.append(board[i][j])

                if len(filtred) != len(set(filtred)):
                    return False

        return True