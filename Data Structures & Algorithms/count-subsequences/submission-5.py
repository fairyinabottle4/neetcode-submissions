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

            take = 0
            dontTake = helper(i + 1, currStr)

            if s[i] == t[len(currStr)]:
                take = helper(i + 1, currStr + s[i])

            res = take + dontTake
            cache[(i, currStr)] = res

            return res

        return helper(0, "")