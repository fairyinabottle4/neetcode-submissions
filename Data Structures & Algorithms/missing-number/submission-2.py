class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums_xor = 0
        for num in nums:
            nums_xor = num ^ nums_xor
        for i in range(len(nums) + 1):
            nums_xor = nums_xor ^ i
        return nums_xor