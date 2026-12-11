from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        queue = deque()
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        res = -1

        for r in range(ROWS):
            for c in range(COLS):
                # add all the rotten fruit to the queue
                if grid[r][c] == 2:
                    queue.append((r, c))

        while queue:
            level_size = len(queue)
            for _ in range(level_size):
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc
                    if (nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or grid[nr][nc] != 1):
                        continue
                    else:
                        grid[nr][nc] = 2
                        queue.append((nr, nc))
            res += 1

        for r in range(ROWS):
            for c in range(COLS):
                # add all the rotten fruit to the queue
                if grid[r][c] == 1:
                    return -1

        return max(0, res)