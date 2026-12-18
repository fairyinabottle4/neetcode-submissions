class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        cache = [[None] * n for _ in range(m)]
        print(cache)
        def helper(i, j):
            if i >= m or j >= n:
                return 0
            
            if (i == m - 1) and (j == n - 1):
                return 1
            
            if cache[i][j] is not None:
                return cache[i][j]
            
            res = helper(i + 1, j) + helper(i, j + 1)
            cache[i][j] = res
            return res
        
        return helper(0,0)