class Solution:
    def checkValidString(self, s: str) -> bool:
        
        cache = {}

        def dfs(i, count): # count is the number of left 
            if count < 0:
                return False

            if i == len(s):
                return count == 0

            if (i, count) in cache:
                return cache[(i, count)]

            if s[i] == '(':
                toAdd = dfs(i + 1, count + 1)
                cache[(i, count)] = toAdd
                return toAdd
            if s[i] == ')':
                toAdd = dfs(i + 1, count - 1)
                cache[(i, count)] = toAdd
                return toAdd
            if s[i] == '*':
                toAdd = (dfs(i + 1, count + 1) or dfs(i + 1, count) or dfs(i + 1, count - 1))
                cache[(i, count)] = toAdd
                return toAdd
        
        return dfs(0, 0)
