class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS = len(board)
        COLS = len(board[0])

        def dfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or board[r][c] == 'X' or board[r][c] == '#':
                # question says we modify the grid in place, so no need to return anything
                return
            
            board[r][c] = '#'
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for c in range(COLS):
            # for all the squares in the first row
            dfs(0, c)
            # for all the squares in the last row
            dfs(ROWS - 1, c)

        for r in range(ROWS):
            # for all the squares in first col
            dfs(r, 0)
            # for all the squares in last col
            dfs(r, COLS - 1)

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                if board[r][c] == '#':
                    board[r][c] = 'O'
                
        