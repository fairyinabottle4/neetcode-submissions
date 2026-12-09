class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def helper(curr, open, close):
            
            if close > open:
                return
            if len(curr) >= 2 * n:
                res.append(curr)
                return
            
            if open < n:
                curr += "("
                open += 1
                helper(curr, open, close)
                curr = curr[:-1]
                open -= 1
            if open > close:
                curr += ")"
                close += 1
                helper(curr, open, close)

        helper("", 0, 0)

        return res        