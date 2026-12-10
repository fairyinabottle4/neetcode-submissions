class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        res = 0

        def helper(r, c):
            
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0):
                return 0
                        
            grid[r][c] = 0
            area = 1 + helper(r + 1, c) + helper(r - 1, c) + helper(r, c + 1) + helper(r, c - 1)
            return area

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    area = helper(r, c)
                    res = max(res, area)

        return res
        
        