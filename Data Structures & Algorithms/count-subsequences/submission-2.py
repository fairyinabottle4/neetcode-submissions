class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        
        cache = [[None] * (len(t)+1) for _ in range((len(s)+1))]
        def helper(i, j):
            if j == len(t):
                return 1
            
            if i >= len(s):
                return 0

            if cache[i][j] is not None:
                return cache[i][j]
            # we have 2 choices. Either we take the current letter, or we don't 
            take = 0
            dontTake = 0
            if s[i] == t[j]:
                take = helper(i + 1, j + 1) # we take
            dontTake = helper(i + 1, j) # we don't take
            res = take + dontTake
            cache[i][j] = res
            return res # find total number of ways
        
        return helper(0, 0)
