class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for i in range(len(board)): 
            row_set = set() 
            for j in board[i]: 
                if j == ".": 
                    continue
                if j in row_set: 
                    return False
                row_set.add(j)

        for row in range(len(board)): 
            column_set = set()
            for column in range(len(board)): 
                col = board[column][row]
                if col == ".":
                    continue
                if col in column_set: 
                    return False
                column_set.add(col)

        for row in range(0, len(board), 3): 
            for column in range(0, len(board), 3): 
                three_set = set()
                for r in range(3): 
                    for c in range(3): 
                        three = board[row + r][column +c]
                        if three == ".": 
                            continue
                        if three in three_set: 
                            return False
                        three_set.add(three)

        return True