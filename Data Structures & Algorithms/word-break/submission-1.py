class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        cache = [None] * len(s)

        def helper(i):

            if i >= len(s):
                return True
            if cache[i] is not None:
                return cache[i]
            for word in wordDict:
                length = len(word)
                substr = s[i:i + length]
                if substr in wordDict:
                    if (helper(i + length)):
                        toAdd = True
                        cache[i] = toAdd
                        return toAdd
                # no else condition. Move on to next word
            toAdd = False
            cache[i] = toAdd
            return toAdd            

        return helper(0)