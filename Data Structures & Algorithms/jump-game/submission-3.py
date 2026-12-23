class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        cache = [None] * len(nums)
        def helper(i):
            res = False

            if i == len(nums) - 1:
                return True
            if i >= len(nums):
                return False


            if cache[i] is not None:
                return cache [i]     
            value = nums[i]

            for j in range(1, value + 1):
                res = res or helper(i + j)
            cache[i] = res
            return res
        
        return helper(0)