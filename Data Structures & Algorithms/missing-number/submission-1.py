class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        hashset = set(nums)
        missingNum = -1
        for i in range(len(nums) + 1):
            if i not in hashset:
                missingNum = i
        return missingNum