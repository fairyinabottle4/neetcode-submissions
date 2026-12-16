class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        cache = [None] * (amount+1)

        def helper(target):
            arr = []
            if target == 0:
                return 0
            if target < 0:
                return float('inf')
            if cache[target] is not None:
                return cache[target]

            for coin in coins:
                remainder = target - coin
                result = 1 + helper(remainder)
                arr.append(result)

            res = min(arr)
            cache[target] = res
            return res
        
        res = helper(amount)
        if res == float('inf'):
            return -1
        return res
