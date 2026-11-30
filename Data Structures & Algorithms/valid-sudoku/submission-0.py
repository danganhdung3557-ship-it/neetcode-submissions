class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        '''
        // each row must contain the digits 1-9 without duplicates.
        // each column must contant the digits 1-9 without duplicates.
        // each of the nine 3x3 sub-boxes of the grid must contain the digits 1-9 without duplicates.

        square = (r/3, c/3) -> square[(r//3), (c//3)] -> Using single tuple key inside

        '''
        # remove the duplicate in rows, columns, and square
        rows = defaultdict(set)
        columns = defaultdict(set)
        square = defaultdict(set)


        #iterate each rows and columns
        for r in range(9):
            for c in range(9):
                #move on the other digit if there is "."
                if board[r][c] in ".":
                    continue

                #check if the number already in rows, columns, and square
                if (board[r][c]) in rows[r] or board[r][c] in columns[c] or board[r][c] in square[(r//3, c//3)]:
                    return False
                
                #updating the number inside the sudoku board
                rows[r].add(board[r][c])
                columns[c].add(board[r][c])
                square[(r//3, c//3)].add(board[r][c])
        return True