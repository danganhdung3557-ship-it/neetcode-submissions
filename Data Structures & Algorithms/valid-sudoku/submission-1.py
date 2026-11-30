class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        '''
        // Each row must contain the digits 1-9 without duplicates
        // Each column must contain the digits 1-9 without duplicates
        // Each of the 3x3 boxes contain no duplicates

        -> rows, columns, square are using hashSet to remove duplicate.

        square = (r//3, c//3)
        '''
        
        #removes duplicates from hashSet

        rows = defaultdict(set)
        columns = defaultdict(set)
        square = defaultdict(set)

        for r in range(9):
            for c in range(9):

                #if there is a "." skip it.
                if board[r][c] in ".":
                    continue
                
                #check whether there is a duplicate number in rows, columns or squares
                if board[r][c] in rows[r] or board[r][c] in columns[c] or board[r][c] in square[(r//3, c//3)]:
                    return False
                
                #update the number inside the sokudo board
                rows[r].add(board[r][c])
                columns[c].add(board[r][c])
                square[(r//3,c//3)].add(board[r][c])
        return True
                


