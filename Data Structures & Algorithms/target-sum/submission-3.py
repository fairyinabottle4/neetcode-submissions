class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        
        offset = sum(nums)
        cache = [[None] * (2 * offset + 1) for _ in range(len(nums))]

        def helper(i, amount):
            total = 0 
            amountCopyPos = amount # we use this for positive num calculations
            amountCopyNeg = amount # we use this for negative num calculations
            if i >= len(nums):
                if amount == target:
                    return 1
                return 0
            
            if cache[i][amount + offset] is not None:
                return cache[i][amount + offset]

            # current number is negative
            amountCopyNeg -= nums[i]

            # current number is positive
            amountCopyPos += nums[i]
            total = helper(i + 1, amountCopyNeg) + helper(i + 1, amountCopyPos)
            cache[i][amount + offset] = total
            return total
        
        return helper(0, 0)
