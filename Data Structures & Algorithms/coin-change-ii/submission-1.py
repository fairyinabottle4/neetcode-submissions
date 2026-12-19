class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        cache = [[None] * (amount+1) for _ in range(len(coins))]
        def helper(i, target):
            total = 0
            if target == 0:
                return 1
            if target < 0 or i == len(coins):
                return 0
            if cache[i][target] is not None:
                return cache[i][target]

            remaining = target - coins[i]
            pick = helper(i, remaining)
            dontPick = helper(i + 1, target)
            total += pick
            total += dontPick
            cache[i][target] = total
            return total
            
        return helper(0, amount)



            