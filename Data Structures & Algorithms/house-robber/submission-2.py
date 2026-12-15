class Solution:
    def rob(self, nums: List[int]) -> int:
        
        cache = [None] * len(nums)

        def helper(i):
            if i >= len(nums):
                return 0
            
            if cache[i] is not None:
                return cache[i]
            
            # rob
            rob = nums[i] + helper(i + 2)
            # don't rob
            noRob = helper(i + 1)
            res = max(rob, noRob)
            cache[i] = res
            return res
            

        return max(helper(0), helper(1))
