
class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        cache = [[None] * (len(s2)+1) for _ in range(len(s1)+1)]

        if len(s1) + len(s2) != len(s3):
            return False
        def helper(i, j):
            # We've consumed both strings.
            if i == len(s1) and j == len(s2):
                return True

            if cache[i][j] is not None:
                return cache[i][j]

            k = i + j

            # Try taking the next character from s1.
            takeS1 = False
            if i < len(s1) and s1[i] == s3[k]:
                takeS1 = helper(i + 1, j)

            # Try taking the next character from s2.
            takeS2 = False
            if j < len(s2) and s2[j] == s3[k]:
                takeS2 = helper(i, j + 1)

            cache[i][j] = takeS1 or takeS2

            return cache[i][j]



        return helper(0, 0)
