class Solution:
    def numDecodings(self, s: str) -> int:
        
        count = 0
        cache = [None] * len(s)

        def helper(i):
            nonlocal count
            if i >= len(s):
                return 1
            if s[i] == '0':
                return 0
            if cache[i] is not None:
                return cache[i]
            
            if i < len(s) - 1 and int(s[i:i + 2]) <= 26:
                res = helper(i + 1) + helper(i + 2)
                cache[i] = res
                return res
            else:
                res = helper(i + 1)
                cache[i] = res
                return res

        return helper(0)