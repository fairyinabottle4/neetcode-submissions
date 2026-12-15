class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        cache = [None] * (len(cost) + 2)
        def helper(i):
            if i >= len(cost):
                return 0
            if cache[i] is not None:
                return cache[i]
            
            upOne = helper(i + 1)
            upTwo = helper(i + 2)
            res = cost[i] + min(helper(i + 1), helper(i + 2))

            cache[i] = res

            return res

        res = min(helper(0), helper(1))
        return res