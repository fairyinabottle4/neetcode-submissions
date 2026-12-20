class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        cache = [[None] * len(word2) for _ in range(len(word1))]

        def helper(i, j):
            count = 0
            if i >= len(word1):
                # return num of remaining characters in word2
                return len(word2) - j

            if j >= len(word2):
                # return num of remaining characters in word1
                return len(word1) - i
            
            if cache[i][j] is not None:
                return cache[i][j]
            # case 1: characters at current indices match
            currMatch = 0
            if word1[i] == word2[j]:
                toAdd = helper(i + 1, j + 1)
                cache[i][j] = toAdd
                return toAdd
            else:
                # case 2a: insert
                insertCase = 1 + helper(i, j + 1)
                # case 2b: delete
                deleteCase = 1 + helper(i + 1, j)
                # case 2c: replace
                replaceCase = 1 + helper(i + 1, j + 1)

                toAdd = min(insertCase, deleteCase, replaceCase)
                cache[i][j] = toAdd
                return toAdd
        
        return helper(0,0)
            