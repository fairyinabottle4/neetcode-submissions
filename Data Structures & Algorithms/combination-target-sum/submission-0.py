class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        combi = []

        def helper(i):
            # base case
            if sum(combi) == target:
                res.append(combi.copy())
                return

            if sum(combi) > target or i >= len(nums):
                return #already exceeded, no point continuing

            
            combi.append(nums[i])

            if sum(combi) <= target:
                helper(i)
                        
            combi.pop()
            helper(i+1)


        helper(0)
        return res
            
            
