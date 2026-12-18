class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        currSum = 0

        for i in range(len(nums)):
            currSum = max(nums[i] + currSum, nums[i])
            res = max(res, currSum)
        return res