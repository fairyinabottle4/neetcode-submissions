class Solution:
    def jump(self, nums: List[int]) -> int:
        
        cache = [None] * len(nums)

        def helper(i):
            ret = float('inf')
            if i >= len(nums) - 1:
                return 0
            if cache[i] is not None:
                return cache[i]
            val = nums[i]
            for j in range(1, val + 1):
                res = 1 + helper(i + j)
                ret = min(ret, res)

            cache[i] = ret
            return ret
        
        return helper(0)