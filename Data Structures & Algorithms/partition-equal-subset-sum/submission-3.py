class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        
        total = sum(nums)
        target = total // 2

        cache = [[None] * (target + 1) for _ in range(len(nums)) ]

        def helper(i, acc):
            if i >= len(nums) or acc >= target:
                return False

            if cache[i][acc] is not None:
                return cache[i][acc]
            currSum = acc + nums[i]
            if currSum == target:
                cache[i][acc] = True
                return True
            
            
            include = helper(i + 1, currSum)
            dontInclude = helper(i + 1, acc)
            res = include or dontInclude
            cache[i][acc] = res
            return res
        
        return helper(0, 0)
