class Solution:
    def climbStairs(self, n: int) -> int:
        cache = [None] * (n+1)
        def helper(n):
            
            if n == 0:
                return 1
            if n < 0:
                return 0
            if cache[n] is not None:
                return cache[n]
            res = helper(n - 1) + helper(n - 2)
            cache[n] = res
            return res

        return helper(n)
        