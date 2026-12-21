class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        cache = [[None] * len(matrix[0]) for _ in range(len(matrix))]

        def helper(i, j):
            if i >= len(matrix) or j >= len(matrix[i]) or i < 0 or j < 0:
                # if out of bounds
                return 0
            if cache[i][j] is not None:
                return cache[i][j]
            up = 0
            down = 0
            left = 0
            right = 0
            if i < len(matrix) - 1:
                # can check down
                if matrix[i + 1][j] > matrix[i][j]:
                    down = 1 + helper(i + 1, j)
            if i > 0:
                # can check up
                if matrix[i - 1][j] > matrix[i][j]:
                    up = 1 + helper(i - 1, j)
            if j < len(matrix[i]) - 1:
                # can check right
                if matrix[i][j + 1] > matrix[i][j]:
                    right = 1 + helper(i, j + 1)
            if j > 0:
                # can check left
                if matrix[i][j - 1] > matrix[i][j]:
                    left = 1 + helper(i, j - 1)
            toAdd = max(up, down, left, right, 1)
            cache[i][j] = toAdd
            return toAdd

        
        # iterate through the matrix and call the helper on each
        res = 0 # res tracks the maximum
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                pathLen = helper(i, j)
                res = max(pathLen, res)

        return res