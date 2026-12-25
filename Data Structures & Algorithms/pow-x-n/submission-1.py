class Solution:
    def myPow(self, x: float, n: int) -> float:
        
        def helper(x, n):
            if x == 0:
                return 0
            if n == 0:
                return 1
            
            num = helper(x, n // 2)
            num = num * num
            if n % 2 == 1:
                return num * x
            else:
                return num
        
        if n < 0:
            res = helper(x, -n)
            return 1/res
        else:
            return helper(x, n)
