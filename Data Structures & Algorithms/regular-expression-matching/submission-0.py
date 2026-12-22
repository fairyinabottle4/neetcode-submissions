class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        cache = [[None] * (len(p)+1) for _ in range(len(s)+1)]
        def helper(i, j):
            if i >= len(s) and j >= len(p):
                return True
            if j >= len(p):
                return False
            
            if cache[i][j] is not None:
                return cache[i][j]

            match = i < len(s) and (s[i] == p[j] or p[j] == ".")
            if (j + 1) < len(p) and p[j + 1] == "*":
                toAdd = (helper(i, j + 2) or (match and helper(i + 1, j)))
                cache[i][j] = toAdd
                return toAdd

            if match:
                toAdd = helper(i + 1, j + 1)
                cache[i][j] = toAdd
                return toAdd
            # if i >= len(s) or no match is found, it will automatically fall into this case and return False
            cache[i][j] = False
            return False

        return helper(0, 0)