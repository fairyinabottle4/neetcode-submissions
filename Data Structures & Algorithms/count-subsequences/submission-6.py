class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        
        cache = {}
        def helper(i, currStr):
            if currStr == t:
                return 1
            
            if i >= len(s):
                return 0

            if (i, currStr) in cache:
                return cache[(i, currStr)]
            # we have 2 choices. Either we take the current letter, or we don't 
            dontTake = helper(i + 1, currStr) # we don't take
            newCurrStr = currStr + s[i]
            take = helper(i + 1, newCurrStr) # we take
            res = take + dontTake
            cache[(i, currStr)] = res
            return res # find total number of ways
        
        return helper(0, "")
