class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0] # global best
        currSum = 0 

        for num in nums:
            # two choices at each step
            currSum = max(num + currSum, num)
            # update the global maximum
            res = max(res, currSum)
        return res