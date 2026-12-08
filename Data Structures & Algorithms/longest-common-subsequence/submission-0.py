class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}
        def go(i, j):
            if i == len(text1) or j == len(text2):
                return 0
            if (i, j) in memo:          # 1. lookup
                return memo[(i, j)]
            if text1[i] == text2[j]:
                res = 1 + go(i+1, j+1)
            else:
                res = max(go(i+1, j), go(i, j+1))
            memo[(i, j)] = res          # 2. store
            return res
        return go(0, 0)