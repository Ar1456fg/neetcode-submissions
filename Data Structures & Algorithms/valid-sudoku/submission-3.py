class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            values = [cell for cell in row if cell != "."]
            if len(values) != len(set(values)):
                return False
        cols = [[row[i] for row in board] for i in range(len(board))]
        for col in cols:
            values = [cell for cell in col if cell != "."]
            if len(values) != len(set(values)):
                return False
        grid_mapping = {}
        for i in range(len(board)):
            for j in range(len(cols)):
                if board[i][j] != ".":
                    key = (i // 3, j // 3)
                    if key not in grid_mapping:
                        grid_mapping[key] = [board[i][j]]
                    else:
                        grid_mapping[key].append(board[i][j])
                        if len(grid_mapping[key]) != len(set(grid_mapping[key])):
                            return False
        return True
        