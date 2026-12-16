class Solution:
    def countSubstrings(self, s: str) -> int:
        resLen = 0 
        res = 0
        count = 0

        def helper(l, r):
            nonlocal resLen, res, count

            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                currLen = r - l + 1
                
                if currLen > resLen:
                    res = l
                    resLen = currLen
                r += 1
                l -= 1
        
        # find odd length
        for i in range(len(s)):
            helper(i, i)
        # find even length
        for i in range(len(s)):
            helper(i, i + 1)
        
        return count
        