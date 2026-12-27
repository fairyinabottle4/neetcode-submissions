class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        visited = set()

        heap = [(grid[0][0], 0, 0)]
        visited.add((0, 0))

        while heap:
            l, r, c = heapq.heappop(heap)

            if r == len(grid) - 1 and c == len(grid[0]) - 1:
                return l
            if r < len(grid) - 1: # I can go down
                down_height = grid[r + 1][c]
                higher = max(l, down_height)
                if (r + 1, c) not in visited:
                    visited.add((r + 1, c))
                    heapq.heappush(heap, (higher, r + 1, c))

            if c < len(grid[0]) - 1: # I can go right
                right_height = grid[r][c + 1]
                higher = max(l, right_height)
                if (r, c + 1) not in visited:
                    visited.add((r, c + 1))
                    heapq.heappush(heap, (higher, r, c + 1))
            if r > 0: # i can go up
                up_height = grid[r - 1][c]
                higher = max(l, up_height)
                if (r - 1, c) not in visited:
                    visited.add((r - 1, c))
                    heapq.heappush(heap, (higher, r - 1, c))
            if c > 0: # i can go left
                left_height = grid[r][c - 1]
                higher = max(l, left_height)
                if (r, c - 1) not in visited:
                    visited.add((r, c - 1))
                    heapq.heappush(heap, (higher, r, c - 1))
        


