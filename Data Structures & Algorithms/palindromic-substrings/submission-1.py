class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        def helper(l, r):
            nonlocal count

            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                r += 1
                l -= 1
        
        # find odd length
        for i in range(len(s)):
            helper(i, i)
        # find even length
        for i in range(len(s)):
            helper(i, i + 1)
        
        return count
        