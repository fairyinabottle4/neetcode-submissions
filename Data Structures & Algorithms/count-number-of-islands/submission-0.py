class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        res = 0



        def helper(r, c): 
            # print((r,c))
            # the goal of the helper is simply to turn all connecting 1s to 0s
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0):
                return #if it's out of bounds, simply return
            
            if grid[r][c] == "1":
                grid[r][c] = "0"
                helper(r + 1, c)
                helper(r - 1, c)
                helper(r, c + 1)
                helper(r, c - 1)
            return

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    
                    res += 1
                    helper(r, c)
        
        return res

        